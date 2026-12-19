#############################################################################
## d972_b4_u_idrel_direct_logged_sharded_v3.g
##
## Versioned direct lane wrapper.  It installs the deterministic critical
## pair shard and a no-op rewrite stage, then reuses the frozen U6/158
## producer/checker stages from d972_b4_u_idrel_direct_logged_v1.g.
##
## Set D972_B4_IDREL_SHARD_PAIRS in the GHA prelude.  The cursor sidecar is
## <output>.cursor.json unless D972_B4_IDREL_CURSOR is supplied.
#############################################################################

D972B4ShardedHelper :=
  "search/d972_b4_idrel_logged_onepass_shard_v3.g";;
D972B4ShardedHelperSha :=
  "0cd1e10a85227de32a30d4c72eadc6db2f318377910bc65b5b755da100309418";;
D972B4ShardedHelperText := StringFile(D972B4ShardedHelper);;
if D972B4ShardedHelperText=fail or
   HexSHA256(D972B4ShardedHelperText)<>D972B4ShardedHelperSha then
  Error("d972 sharded IdRel helper SHA drift");
fi;
Read(D972B4ShardedHelper);;
D972B4ShardedVariant := "repo-local-idrel-critical-pair-shard-v3";;
Print("B4_IDREL_SHARDED_V3_HELPER_READY sha=",
  D972B4ShardedHelperSha,"\n");

Read("search/d972_b4_u_idrel_direct_logged_v1.g");;
