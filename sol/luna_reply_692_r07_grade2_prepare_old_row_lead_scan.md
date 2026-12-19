# Task692 reply

The exact old-row scan is implemented and completed serially for all 2,014
authenticated rows. Each row is read as one 1,514-byte lower slice and one
18,144-byte degree-one slice; no family-wide dense matrix is retained. The
packed primitive rejects bytes above 80 and treats the final two lower bytes
as exactly eight auxiliary trits.

Every actual local lower row was nonzero, its first nonzero trit equalled the
declared DAG lead, and that coefficient was one. The logical v480-order scan
then compared the owning degree-zero block, complete four-character
degree-one companion, and final auxiliaries without assuming which came
first.

Real typed diagnostic:

- rows: 2,014;
- distinct global leads: 2,014;
- coefficient-one global leads: 2,014;
- duplicate global leads: 0; collision examples: empty;
- nonnormalization examples: empty;
- global echelonicity: `true`;
- global lead/coefficient digest:
  `1be9a7a806fbb70f5d9825d865004b049d8c0d092a840a0c31ce951b4d5976ee`;
- coefficient-one row/lead digest:
  `37b054b104688d71d9ee6f3bf356bc06a3e8915156b18ca22c68b86cdb3f91e1`;
- duplicate-list digest:
  `37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`;
- local-lead digest:
  `b770c161cf5e3628e0628367b1fd16f59008066dd3d2a361b29710514578f68a`.

The terminal is `TASK554_PREPARE_OLD_ROWS_SCANNED`. The final replay took
4.9536982999998145 seconds with measured peak RSS 296,550,400 bytes. The
production-helper fixtures passed degree-zero, degree-one-before-auxiliary,
auxiliary-only, coefficient-two, zero-row, wrong-local-lead, and duplicate
global-lead cases. All prior bounded fixtures and `py_compile` also passed.

This does not promote the full prepare/P1 route: the four new block artifacts
and independent checker remain pending. Candidate only, `verified=false`. No
checker, workflow, proof, git, GHA, download, or parallel Python was used.

READY_FOR_SOL_OLD_ROW_AUDIT
