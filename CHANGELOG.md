# Changelog

## v1.3.0-rc.2 — 2026-12-12

The [upper-268 review](review268/README.md) excludes size 269 under the stated classification and completion assumptions. This pre-release includes the proof, dependency audit, 236-point witness, two final replay programs and a separate evidence archive. The new constraints on size 268 leave maximum hyperplane sizes 103 and 104 open.

## v1.3.0-rc.1 — 2026-11-26

The [upper-270 pre-release](https://github.com/petershao666/cap-set-problem-f3-7/releases/tag/v1.3.0-rc.1) includes a manuscript, its LaTeX source and a verification record for the five branches at size 271.

## v1.2.0 — 2026-09-06

The certified upper bound decreases from 275 to 274 by excluding every 275-point cap. All eight remaining minimum-direction branches are closed. The new `upper274/` package preserves the source dependency closure, proof and coverage records, integer certificates, and independent verification evidence.

The last certificate passes complete independent replay on 8,807,118 raw matrix rows and 15,885 finite-support evaluations, with final contradiction gap 148,616,699,075. The earlier 88 certificates on 153,548,040 raw rows remain inherited evidence. The release entry point distinguishes quick integration checks from complete replay of the final certificate; neither mode independently reclassifies the published low-dimensional cap families.

The complete41 input retains its explicit published classification and ancillary-list completeness premises. AI assistance and shared verification dependencies are disclosed. The lower bound remains 236; no exact maximum, 237-point construction, upper-270 theorem, human peer review, or publication priority is claimed. No license is assigned. Earlier releases and their assets remain unchanged.

## v1.1.0 — 2026-09-05

The certified upper bound decreases from 279 to 275. This version includes the complete upper-275 source package with its inherited lower-dimensional certificates, fresh complete C++ and Python logs, matching checks on 448 non-timing result lines, separately written audit code for the new 41-cap lemmas and geometry, and a mathematical audit report.

The proof excludes size 276 and larger; the explicit lower bound remains 236. No result at upper 274 or 270 is claimed. The original source package's partial-Python status is retained as historical provenance; the new completed execution is documented separately. v1.0.0 and its files remain available.

## v1.0.0 — 2026-09-05

First public checkpoint: exact upper bound 279, complete Python/C++ verification, and a separate fully ordered matrix audit.
