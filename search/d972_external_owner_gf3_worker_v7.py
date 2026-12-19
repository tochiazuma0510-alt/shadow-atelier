"""Production external-owner v7 client and durable owner.

C owns only transient echelon state.  This module owns the authenticated
append streams and publishes a scalar manifest at explicit checkpoints.
"""
from __future__ import annotations
import argparse, hashlib, json, os, signal, struct, subprocess, time
from pathlib import Path

HEADER = struct.Struct("<4sBBBB10Q")
REC_HEADER = struct.Struct("<4sBBH6Q")
MAGIC_REQ, MAGIC_RESP, REC_MAGIC = b"EOR7", b"EOW7", b"EOT7"
VERSION, MAX_RANK = 7, 4095
DEPENDENT, ACCEPTED, UNKNOWN_RESOURCE, MALFORMED, FATAL, STATS, CLOSED = range(7)

class ProtocolError(ValueError): pass
class NotReady(RuntimeError): pass

def packed(value, size):
    try: view = memoryview(value).cast("B")
    except (TypeError, ValueError) as exc: raise ProtocolError("packed_type") from exc
    if view.ndim != 1 or view.nbytes != size or any(x > 80 for x in view):
        raise ProtocolError("packed_row")
    return view

def pair_code(pivot, coefficient, rank_cap):
    if not isinstance(pivot, int) or not 0 <= pivot < rank_cap or coefficient not in (1, 2):
        raise ProtocolError("pair")
    return struct.pack("<H", 2 * pivot + coefficient - 1)

def decode_pairs(data, rank_cap):
    if len(data) & 1: raise ProtocolError("pair_bytes")
    out = []
    for off in range(0, len(data), 2):
        code = struct.unpack_from("<H", data, off)[0]
        pivot, rem = divmod(code, 2)
        coefficient = rem + 1
        if pivot >= rank_cap or coefficient not in (1, 2):
            raise ProtocolError("pair")
        out.append((pivot, coefficient))
    return out

def first_lead(row, width):
    for t in range(width):
        if (row[t // 4] // (3 ** (t % 4))) % 3:
            return t
    return width

def lead_coefficient(row, lead):
    return (row[lead // 4] // (3 ** (lead % 4))) % 3

def _u64(value, name):
    if type(value) is not int or not 0 <= value < 1 << 64:
        raise ProtocolError(name)
    return value

class OwnerSession:
    """One C service plus Python-owned durable files."""
    def __init__(self, exe, directory, *, width, rank_cap, offer_cap, byte_cap,
                 companion_width=0, session=0, parent_id=0, input_id=0):
        if width <= 0 or width % 4 or companion_width < 0 or companion_width % 4:
            raise ProtocolError("width")
        if not 0 < rank_cap < 4096 or not 0 < offer_cap or not 0 < byte_cap:
            raise ProtocolError("caps")
        self.exe = Path(exe); self.d = Path(directory)
        if not self.exe.is_file(): raise NotReady("compiled_worker_missing")
        self.width, self.companion_width = width, companion_width
        self.p, self.cp = width // 4, companion_width // 4
        self.rank_cap, self.offer_cap, self.byte_cap = rank_cap, offer_cap, byte_cap
        self.session, self.parent_id, self.input_id = (_u64(session, "session"),
            _u64(parent_id, "parent_id"), _u64(input_id, "input_id"))
        self.d.mkdir(parents=True, exist_ok=True)
        self.manifest_path = self.d / "manifest.json"
        self.names = ["basis.bin", "transcript.bin", "offsets.bin", "leads.bin"]
        if self.cp: self.names.insert(1, "companion.bin")
        self._paths = {name: self.d / name for name in self.names}
        self._digest, self._lengths = {}, {}
        self.generation = self.offers = self.accepted = self.logical_bytes = 0
        self.last_id = 0
        self._accepted_ids, self._records = [], []
        if self.manifest_path.exists(): self._resume_manifest()
        else: self._fresh_state()
        self._open_streams()
        self._launch()
        self._stats_check()

    def _fresh_state(self):
        for path in self._paths.values():
            if path.exists() and path.stat().st_size:
                raise ProtocolError("unmanifested_state")
            path.touch()
        off = self._paths["offsets.bin"]
        if off.stat().st_size == 0: off.write_bytes(struct.pack("<Q", 0))
        self._lengths = {n: self._paths[n].stat().st_size for n in self.names}
        self._digest = {n: self._read_prefix_digest(self._paths[n], self._lengths[n]) for n in self.names}
        self.logical_bytes = sum(self._lengths.values())
        self._publish_manifest()

    def _read_prefix_digest(self, path, length):
        h = hashlib.sha256(); left = length
        with path.open("rb") as stream:
            while left:
                chunk = stream.read(min(1 << 20, left))
                if not chunk: raise ProtocolError("short_committed_file")
                h.update(chunk); left -= len(chunk)
        return h

    def _resume_manifest(self):
        try:
            with self.manifest_path.open("r", encoding="utf-8") as stream: m = json.load(stream)
        except (OSError, ValueError) as exc: raise ProtocolError("invalid_manifest") from exc
        required = {"version","schema","session","parent_id","input_id","width",
                    "companion_width","rank_cap","offer_cap","byte_cap","generation",
                    "offers","accepted","logical_bytes","last_id","lengths","sha256"}
        if set(m) != required or m["version"] != VERSION or m["schema"] != "external-owner-v7":
            raise ProtocolError("manifest_schema")
        cfg = (m["session"],m["parent_id"],m["input_id"],m["width"],m["companion_width"],
               m["rank_cap"],m["offer_cap"],m["byte_cap"])
        mine = (self.session,self.parent_id,self.input_id,self.width,self.companion_width,
                self.rank_cap,self.offer_cap,self.byte_cap)
        if cfg != mine: raise ProtocolError("manifest_binding")
        if type(m["lengths"]) is not dict or type(m["sha256"]) is not dict:
            raise ProtocolError("manifest_maps")
        if set(m["lengths"]) != set(self._paths) or set(m["sha256"]) != set(self._paths):
            raise ProtocolError("manifest_files")
        for n in self.names:
            length = m["lengths"][n]
            if type(length) is not int or length < 0 or not self._paths[n].exists() or self._paths[n].stat().st_size < length:
                raise ProtocolError("manifest_length")
            h = self._read_prefix_digest(self._paths[n], length)
            if h.hexdigest() != m["sha256"][n]: raise ProtocolError("committed_corruption")
            self._digest[n], self._lengths[n] = h, length
        parsed_last = self.last_id
        self._parse_prefix(m)
        parsed_last = self.last_id
        for n in self.names:
            with self._paths[n].open("r+b") as stream: stream.truncate(self._lengths[n])
        self.generation, self.last_id = m["generation"], m["last_id"]
        self.logical_bytes = sum(self._lengths.values())
        if m["logical_bytes"] != self.logical_bytes: raise ProtocolError("logical_bytes")
        if m["offers"] != self.offers or m["accepted"] != self.accepted: raise ProtocolError("manifest_counts")
        if m["last_id"] != parsed_last: raise ProtocolError("last_id")

    def _parse_prefix(self, m):
        for key in ("generation","offers","accepted","logical_bytes","last_id"):
            if type(m[key]) is not int or m[key] < 0: raise ProtocolError("manifest_scalar")
        if m["last_id"] >= 1 << 64 or m["logical_bytes"] >= 1 << 64:
            raise ProtocolError("manifest_scalar_range")
        if m["accepted"] > self.rank_cap or m["accepted"] > m["offers"]: raise ProtocolError("manifest_count_range")
        tlen = self._lengths["transcript.bin"]; olen = self._lengths["offsets.bin"]
        if olen != 8 * (m["offers"] + 1): raise ProtocolError("offset_count")
        offset_values = []
        with self._paths["offsets.bin"].open("rb") as off:
            previous = struct.unpack("<Q", off.read(8))[0]
            if previous != 0: raise ProtocolError("offset_origin")
            offset_values.append(previous)
            for index in range(m["offers"]):
                end = struct.unpack("<Q", off.read(8))[0]
                if end < previous or end > tlen: raise ProtocolError("offset_order")
                offset_values.append(end); previous = end
        if previous != tlen: raise ProtocolError("offset_eof")
        if self._lengths["basis.bin"] != m["accepted"] * self.p:
            raise ProtocolError("basis_length")
        if self._lengths["leads.bin"] != m["accepted"] * 16:
            raise ProtocolError("lead_length")
        if self.cp and self._lengths["companion.bin"] != m["accepted"] * self.cp:
            raise ProtocolError("companion_length")
        self.offers = self.accepted = 0
        seen_ids = set()
        with self._paths["transcript.bin"].open("rb") as stream:
            while stream.tell() < tlen:
                start = stream.tell(); head = stream.read(REC_HEADER.size)
                if len(head) != REC_HEADER.size: raise ProtocolError("record_header")
                magic, version, status, reserved, oid, pivot, lead, lc, scale, nq = REC_HEADER.unpack(head)
                if magic != REC_MAGIC or version != VERSION or reserved:
                    raise ProtocolError("record_magic")
                if self.offers and oid <= self.last_id: raise ProtocolError("id_chronology")
                if oid in seen_ids: raise ProtocolError("duplicate_id")
                seen_ids.add(oid)
                if nq > self.rank_cap or start + REC_HEADER.size + 2*nq > tlen:
                    raise ProtocolError("record_count")
                raw = stream.read(2*nq)
                if len(raw) != 2*nq: raise ProtocolError("record_pairs")
                pairs = decode_pairs(raw, self.rank_cap)
                if any(p >= self.accepted for p, _ in pairs): raise ProtocolError("future_pivot")
                if status == DEPENDENT:
                    if any((pivot,lead,lc,scale)): raise ProtocolError("dependent_meta")
                elif status == ACCEPTED:
                    if pivot != self.accepted or not lead < self.width or lc not in (1,2) or scale != lc:
                        raise ProtocolError("accepted_meta")
                    with self._paths["basis.bin"].open("rb") as bf:
                        bf.seek(pivot*self.p); row=bf.read(self.p)
                    if (len(row) != self.p or first_lead(row,self.width) != lead or
                            lead_coefficient(row, lead) != 1):
                        raise ProtocolError("basis_binding")
                    with self._paths["leads.bin"].open("rb") as lf:
                        lf.seek(pivot*16); lr=lf.read(16)
                    if len(lr)!=16 or struct.unpack("<QQ",lr)!=(lead,oid):
                        raise ProtocolError("lead_binding")
                    self._accepted_ids.append(oid); self.accepted += 1
                else: raise ProtocolError("record_status")
                if start != offset_values[self.offers] or stream.tell() != offset_values[self.offers + 1]:
                    raise ProtocolError("record_offset_binding")
                self._records.append((oid,status,pairs,pivot,lead,lc,scale))
                self.offers += 1; self.last_id = oid
        if self.offers != m["offers"] or self.accepted != m["accepted"]: raise ProtocolError("record_counts")

    def _open_streams(self):
        self._streams = {n: self._paths[n].open("ab") for n in self.names}
    def _launch(self):
        args = [str(self.exe),"--serve","--width",str(self.width),"--companion-width",
                str(self.companion_width),"--rank-cap",str(self.rank_cap),"--offer-cap",
                str(self.offer_cap),"--byte-cap",str(self.byte_cap),"--session",str(self.session),
                "--committed-offers",str(self.offers),"--committed-accepted",str(self.accepted),
                "--logical-bytes",str(self.logical_bytes),"--basis",str(self._paths["basis.bin"]),
                "--leads",str(self._paths["leads.bin"])]
        if self.cp: args += ["--companion",str(self._paths["companion.bin"])]
        self.proc = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=None)
    def _read_exact(self, n):
        out = bytearray()
        while len(out) < n:
            part = self.proc.stdout.read(n-len(out))
            if not part: raise ProtocolError("service_eof")
            out.extend(part)
        return bytes(out)
    def _request(self, op, oid=0, row=None, companion=None):
        primary_n = self.p if op == 1 else 0
        companion_n = self.cp if op == 1 else 0
        values = (MAGIC_REQ, VERSION, op, 0, 0, oid, self.offers, self.accepted,
                  0,0,0,0,0,primary_n,companion_n)
        payload = (row.tobytes() if row is not None else b"") + (companion.tobytes() if companion is not None else b"")
        self.proc.stdin.write(HEADER.pack(*values) + payload); self.proc.stdin.flush()
        head = HEADER.unpack(self._read_exact(HEADER.size))
        magic, ver, status, flags, reserved, *v = head
        if magic != MAGIC_RESP or ver != VERSION or flags or reserved:
            raise ProtocolError("response_header")
        rid, offers, accepted, pivot, lead, lc, scale, nq, pn, cn = v
        if rid != oid: raise ProtocolError("response_id")
        if status not in range(DEPENDENT, CLOSED+1) or offers < self.offers or accepted < self.accepted:
            raise ProtocolError("response_counts")
        if status in (UNKNOWN_RESOURCE, MALFORMED, FATAL):
            if (offers != self.offers or accepted != self.accepted or
                    any((pivot, lead, lc, scale, nq, pn, cn))):
                raise ProtocolError("terminal_fields")
        if status in (STATS, CLOSED):
            if rid != 0 or any((pivot, lead, lc, scale, nq, pn, cn)):
                raise ProtocolError("control_fields")
        if nq > self.rank_cap or pn > self.p or cn > self.cp:
            raise ProtocolError("response_length_bound")
        if status == DEPENDENT and (pn != 0 or cn != self.cp):
            raise ProtocolError("dependent_lengths")
        if status == ACCEPTED and (pn != self.p or cn != self.cp):
            raise ProtocolError("accepted_lengths")
        raw = self._read_exact(2*nq+pn+cn)
        return status, rid, offers, accepted, pivot, lead, lc, scale, decode_pairs(raw[:2*nq], self.rank_cap), raw[2*nq:2*nq+pn], raw[2*nq+pn:]

    def offer(self, row_id, row, companion=None):
        if self.proc.poll() is not None: raise NotReady("service_stopped")
        row = packed(row, self.p)
        if self.cp: companion = packed(companion, self.cp)
        elif companion is not None: raise ProtocolError("unexpected_companion")
        row_id = _u64(row_id, "row_id")
        if self.offers and row_id <= self.last_id: raise ProtocolError("id_chronology")
        old_offers, old_accepted = self.offers, self.accepted
        result = self._request(1, row_id, row, companion)
        status, rid, offers, accepted, pivot, lead, lc, scale, pairs, primary, comp = result
        if status == UNKNOWN_RESOURCE:
            return {"status": "UNKNOWN_RESOURCE", "row_id": rid, "reductions": pairs}
        if status in (MALFORMED, FATAL): raise ProtocolError("offer_service_failure")
        if status not in (DEPENDENT, ACCEPTED): raise ProtocolError("offer_not_successful")
        if offers != old_offers+1 or accepted not in (old_accepted,old_accepted+1):
            raise ProtocolError("offer_counter")
        if status == DEPENDENT:
            if (any((pivot, lead, lc, scale)) or accepted != old_accepted or primary or
                    (self.cp and len(comp)!=self.cp) or (not self.cp and comp)):
                raise ProtocolError("dependent_payload")
        else:
            if accepted != old_accepted+1 or pivot != old_accepted or len(primary)!=self.p or (self.cp and len(comp)!=self.cp) or (not self.cp and comp):
                raise ProtocolError("accepted_payload")
            if (first_lead(primary,self.width) != lead or lead_coefficient(primary, lead) != 1 or
                    lc not in (1,2) or scale != lc):
                raise ProtocolError("accepted_normalization")
        if any(p >= old_accepted for p,_ in pairs): raise ProtocolError("future_pivot")
        charge = 56 + 2*len(pairs) + 8
        if status == ACCEPTED: charge += self.p + self.cp + 16
        if old_offers >= self.offer_cap or self.logical_bytes + charge > self.byte_cap:
            raise ProtocolError("local_cap_mismatch")
        self._append_record(status, rid, pivot, lead, lc, scale, pairs, primary, comp, charge)
        return {"status":status,"row_id":rid,"reductions":pairs,"pivot":pivot,"lead":lead,"leading_coefficient":lc,"scale":scale,"normalized":primary,"companion":comp}

    def _write(self, name, data):
        if not data: return
        self._streams[name].write(data); self._streams[name].flush()
        self._digest[name].update(data); self._lengths[name] += len(data)

    def _append_record(self,status,oid,pivot,lead,lc,scale,pairs,primary,comp,charge):
        before = sum(self._lengths.values())
        record = REC_HEADER.pack(REC_MAGIC,VERSION,status,0,oid,pivot if status==ACCEPTED else 0,
                                  lead if status==ACCEPTED else 0,lc if status==ACCEPTED else 0,
                                  scale if status==ACCEPTED else 0,len(pairs))
        record += b"".join(pair_code(p,c,self.rank_cap) for p,c in pairs)
        self._write("transcript.bin",record)
        self._write("offsets.bin",struct.pack("<Q",self._lengths["transcript.bin"]))
        if status == ACCEPTED:
            self._write("basis.bin",primary)
            if self.cp: self._write("companion.bin",comp)
            self._write("leads.bin",struct.pack("<QQ",lead,oid))
        self.offers += 1; self.last_id = oid
        if status == ACCEPTED: self.accepted += 1
        self.logical_bytes = sum(self._lengths.values())
        if self.logical_bytes != before + charge: raise ProtocolError("byte_charge")

    def _stats_check(self):
        result = self._request(2)
        if result[0] != STATS or result[1] != 0 or result[2] != self.offers or result[3] != self.accepted:
            raise ProtocolError("stats_binding")

    def checkpoint(self):
        self._stats_check()
        for stream in self._streams.values(): stream.flush(); os.fsync(stream.fileno())
        self.generation += 1
        self._publish_manifest()
        return self.generation

    def _manifest(self):
        return {"version":VERSION,"schema":"external-owner-v7","session":self.session,
                "parent_id":self.parent_id,"input_id":self.input_id,"width":self.width,
                "companion_width":self.companion_width,"rank_cap":self.rank_cap,
                "offer_cap":self.offer_cap,"byte_cap":self.byte_cap,"generation":self.generation,
                "offers":self.offers,"accepted":self.accepted,"logical_bytes":self.logical_bytes,
                "last_id":self.last_id,"lengths":self._lengths.copy(),
                "sha256":{n:self._digest[n].copy().hexdigest() for n in self.names}}

    def _publish_manifest(self):
        data = json.dumps(self._manifest(),sort_keys=True,separators=(",",":")).encode()
        tmp = self.d / "manifest.tmp"
        with tmp.open("wb") as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        os.replace(tmp,self.manifest_path)
        if os.name != "nt":
            fd = os.open(self.d,os.O_RDONLY)
            try: os.fsync(fd)
            finally: os.close(fd)

    def cursor(self, origin_count, actor_order=(0,1,2,3)):
        if type(origin_count) is not int or origin_count < 0 or tuple(actor_order) != (0,1,2,3):
            raise ProtocolError("cursor_args")
        tail = self.offers - origin_count
        origin_complete = self.offers >= origin_count
        if tail < 0: tail = 0
        index, actor = divmod(tail,4)
        next_pivot = index if index < len(self._accepted_ids) else None
        next_source_id = self._accepted_ids[index] if index < len(self._accepted_ids) else None
        next_id = None if self.last_id == (1<<64)-1 else self.last_id+1
        return {"accepted_ids":tuple(self._accepted_ids),"origin_complete":origin_complete,
                "next_fifo_pivot":next_pivot,"next_fifo_source_id":next_source_id,
                "next_actor_index":actor if next_pivot is not None else None,
                "expected_next_id":next_id,"fifo_exhausted":tail >= 4*self.accepted}

    def finalize(self, origin_count):
        c = self.cursor(origin_count)
        if self.offers != origin_count + 4*self.accepted or not c["origin_complete"] or not c["fifo_exhausted"]:
            raise ProtocolError("cursor_incomplete")
        return c

    def close(self):
        if getattr(self,"proc",None) is None or self.proc.poll() is not None: return
        try:
            result = self._request(3)
            if (result[0] != CLOSED or result[1] != 0 or
                    result[2] != self.offers or result[3] != self.accepted or
                    any(result[4:8]) or result[8] or result[9] or result[10]):
                raise ProtocolError("closed_response")
            try: rc = self.proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.proc.kill(); rc = self.proc.wait(timeout=5)
            if rc != 0 or self.proc.stdout.read(1):
                raise ProtocolError("close_exit")
        finally:
            for stream in self._streams.values(): stream.close()
            self.proc = None

def _fixture(args):
    rows = [bytes((1,0)), bytes((0,1)), bytes((2,0)), bytes((0,2)),
            bytes((1,1)), bytes((0,0)), bytes((2,1)), bytes((1,2)),
            bytes((3,0)), bytes((0,3)), bytes((4,0)), bytes((0,4)),
            bytes((1,3)), bytes((3,1)), bytes((2,2)), bytes((0,0))]
    comps = [bytes((2,0)), bytes((0,2)), bytes((1,0)), bytes((0,1)),
             bytes((3,1)), bytes((0,0)), bytes((2,2)), bytes((1,3)),
             bytes((4,0)), bytes((0,4)), bytes((3,2)), bytes((2,3)),
             bytes((1,4)), bytes((4,1)), bytes((2,4)), bytes((0,0))]
    owner = OwnerSession(args.exe,args.directory,width=8,companion_width=8,rank_cap=8,
                         offer_cap=32,byte_cap=1<<20,session=17,parent_id=19,input_id=23)
    for i,(row,comp) in enumerate(zip(rows,comps)):
        if i < owner.offers: continue
        owner.offer(i+1,row,comp)
        if i == 3: owner.checkpoint()
        if args.kill_after and owner.offers == args.kill_after:
            os.kill(os.getpid(), signal.SIGKILL)
    owner.checkpoint(); owner.close()
    print(json.dumps({"fixture":"COMPILED_C_PYTHON_V7","offers":owner.offers,"accepted":owner.accepted}))
    
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--exe", required=True)
    ap.add_argument("--directory", required=True)
    ap.add_argument("--kill-after", type=int, default=0)
    args = ap.parse_args()
    if args.fixture: _fixture(args)


