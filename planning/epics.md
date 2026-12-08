# OsdagBridge epics (draft)

18 epics from the v2.5 issue register, rewritten. Each one becomes an issue of type **Epic** in
OsdagBridge-Project-Management once the Epic type exists. Its issues are then linked as sub-issues.
Owner, dates and target release are left for the leads to set.

Format for the import script: each epic starts with `## EP-xx · Title`, then one `Fields:` line,
then the issue body.

---

## EP-01 · Approve the design basis and the scope of each release
Fields: team=Structural Design & Optimisation | workstream=Codal Requirements & DDCL | priority=High

Everything we build and verify depends on which code editions and clauses we follow. Today that isn't written down in one approved place, so two people can check the same result against different rules. This epic settles the design basis (DDCL) and says exactly what each release supports.

**Done when**
- [ ] There's an approved, dated register of code editions and amendments (IRC and IS), with the hierarchy between them
- [ ] DDCL chapters for analysis, loading, construction stages, design and detailing are updated and approved
- [ ] Default values and the list of supported capabilities are approved and published
- [ ] Worked examples and hand calculations are published for the supported scope

**Issues:** REQ-01 Approve governing code editions and the IRC/IS hierarchy · REQ-03 Update DDCL analysis, loading and construction-stage methods · REQ-06 Complete DDCL design and detailing methods · REQ-09 Approve DDCL defaults and the supported-capability register · REQ-11 Publish worked examples, hand calculations and DDCL tutorials

---

## EP-02 · Verify input and model integrity
Fields: team=Structural Modelling & Analysis | workstream=Structural Modelling | priority=High

If the model is wrong, every result after it is wrong too. This epic makes sure the geometry, supports, sections, materials and units that go into the analysis are exactly what the user entered, and that bad input is rejected instead of silently accepted.

**Done when**
- [ ] Geometry, supports and section mapping are checked against independent references for the supported bridge types
- [ ] Segmented girders with member-specific sections are supported
- [ ] Input and result data follow one agreed schema, and units convert correctly on repeated designs
- [ ] Invalid engineering input is rejected with a clear message
- [ ] Database start-up failures are reported, not ignored

**Issues:** MOD-01 Segmented girders and member-specific sections · MOD-02 Correct geometry, supports and section catalogue mapping · DATA-01 Canonical input/result schemas · DATA-02 Version input files and fix repeated unit conversion · DATA-03 Enforce input validation in Core · DATA-04 Handle database initialisation failures

---

## EP-03 · Verify loads, vehicles and load combinations
Fields: team=Structural Modelling & Analysis | workstream=Loading & Load Combinations | priority=High

Loads drive every design check. This epic verifies that permanent loads, vehicles, braking, environmental actions, fatigue vehicles and combination factors match the approved clauses, and adds the custom loads that NHAI and other users have asked for.

**Done when**
- [ ] Permanent loads, braking, environmental and fatigue loads match independent hand calculations
- [ ] Moving-load placement finds the critical position and can be replayed
- [ ] Combinations and traffic factors match the approved code clauses
- [ ] Custom loads (including utility and pipeline loads) work end to end
- [ ] Each assessment item (jack loading, wearing-course thermal) has a recorded decision

**Issues:** LOAD-01 Braking loads · LOAD-02 Custom combination propagation · LOAD-03 Custom, utility and pipeline loads · LOAD-04 Custom vehicles and traffic · LOAD-08 Critical moving-load placement · LOAD-10 Deck jack loading during tyre replacement · LOAD-11 Wearing-course thermal actions · LOAD-12 Permanent-load inventory and equilibrium · LOAD-13 Environmental loading and restraint · LOAD-14 Combination generation and traffic factors · LOAD-15 Fatigue vehicle search and stress ranges

---

## EP-04 · Finish integrating the analysis engine into Core
Fields: team=Structural Modelling & Analysis | workstream=Structural Analysis Engine | priority=Medium

The OpenSeesPy-based analysis engine is moving into Core (Core PR #73, Desktop PR #57). This epic finishes that move, shows that results are the same as before, and only then retires the old dependencies.

**Done when**
- [ ] Core #73 and Desktop #57 are reviewed and merged
- [ ] Results from the integrated engine match the previous engine on the benchmark cases
- [ ] An architecture note records how the engine is packaged and versioned inside Core
- [ ] Legacy dependencies are removed after the parity check is accepted

**Issues:** ENG-01 Integrate the analysis engine into Core and retire legacy dependencies

---

## EP-05 · Verify analysis results for composite bridges
Fields: team=Testing & Engineering Verification | workstream=Engineering Verification & Validation | priority=High

The analysis has to give the right forces, at the right stage, with the right signs. This epic checks construction-stage and composite results against hand calculations and benchmark bridges, with agreed tolerances. Agreement with MIDAS alone doesn't count; it has to be backed by an independent calculation.

**Done when**
- [ ] Analysis jobs run reliably and in isolation
- [ ] Construction-stage analysis and load history are implemented and checked
- [ ] Composite stiffness, signed concurrent demands and transverse member forces match references
- [ ] The 20 m and 35 m benchmark bridges are complete, within documented tolerances
- [ ] External validation and expert beta testing are arranged

**Issues:** ANA-01 Stabilise analysis jobs · ANA-02 Construction-stage analysis · ANA-03 Composite stiffness and modular ratios · ANA-05 Signed concurrent demands · ANA-06 Transverse member forces · ANA-07 Vehicle-search convergence · MOD-03 Bearing actions · VER-01 20 m benchmark · VER-02 35 m benchmark · VER-04 Benchmark matrix and tolerances · VER-07 External validation and beta testing

---

## EP-06 · Verify all main girder design checks
Fields: team=Structural Design & Optimisation | workstream=Steel Design | priority=High

The main girder checks decide whether a design passes. The audit found several places where a check could pass when it shouldn't, or be skipped without anyone noticing. This epic verifies every supported steel and composite girder check against the code and hand calculations, and makes sure a missing or invalid check can never produce PASS.

**Done when**
- [ ] A missing, invalid or skipped mandatory check gives FAIL or INCOMPLETE, never PASS
- [ ] Shear (post-critical and tension field), bending–shear interaction, LTB, classification and flexure match hand calculations
- [ ] Stresses, camber, deflection and fatigue checks are verified, including construction stages
- [ ] Creep and shrinkage are implemented, or clearly marked as unsupported
- [ ] Each check cites its code clause and has pytest coverage

**Issues:** DES-01 Fail-closed design verdicts · DES-02 Camber and deflection · DES-03 Stresses and construction-stage stresses · DES-04 Lateral-torsional buckling · DES-05 Post-critical shear · DES-06 Tension field shear and anchorage · DES-07 Bending–shear interaction · DES-08 Classification and composite flexure · DES-09 Creep, shrinkage and notional size · DES-12 Fatigue checks

---

## EP-07 · Verify deck and ancillary design checks
Fields: team=Structural Design & Optimisation | workstream=Concrete Design | priority=High

A bridge is more than its main girders. This epic covers the deck slab, stiffeners, cross-bracing, end diaphragms, shear connectors and connections, completing what's missing and verifying what exists.

**Done when**
- [ ] Deck slab design and reinforcement detailing match hand calculations
- [ ] Stiffeners, cross-bracing and shear connectors are verified, using the actual member geometry
- [ ] End diaphragms, splices, gussets and stiffener welds are designed
- [ ] There's a recorded decision on whether substructure design is in scope

**Issues:** ANC-01 End diaphragm design · ANC-02 Splices and gusset connections · ANC-04 Stiffener welds · ANC-05 Cross-bracing · ANC-06 Stiffeners · ANC-07 Deck slab and reinforcement · ANC-08 Shear connectors · ANC-09 Substructure scope

---

## EP-08 · Verify the optimisation workflow
Fields: team=Structural Design & Optimisation | workstream=Design Optimisation | priority=High

Optimisation should only ever suggest a design that has actually been re-analysed and passes every check. This epic makes that true for the supported optimisation, and plans the multi-objective version.

**Done when**
- [ ] Each optimised design is re-analysed and passes all mandatory checks
- [ ] Constraints and objectives are documented and tested
- [ ] There's an agreed plan for multi-objective optimisation and 3psLCCA

**Issues:** OPT-01 Verified optimisation and re-analysis · OPT-02 Plan multi-objective optimisation and 3psLCCA

---

## EP-09 · Build one benchmark test suite
Fields: team=Testing & Engineering Verification | workstream=Software Testing | priority=Medium

Our tests are spread across repositories and some of them only check that code runs. This epic brings them together, including what's reusable from BridgeProof, into one suite that checks engineering results.

**Done when**
- [ ] pytest unit tests cover the engineering and data contracts
- [ ] An integration and regression suite runs the benchmark bridges
- [ ] There's a clear record of which engineering checks are covered and which aren't

**Issues:** QA-01 pytest unit tests for engineering and data contracts · QA-02 Integration and regression suite

---

## EP-10 · Make Core, results, plots and reports agree
Fields: team=Results & Engineering Plots | workstream=Results Processing & Presentation | priority=High

The same number should look the same everywhere: in Core, in the results tables, in the plots and in the report. This epic checks that it does, fixes the report gaps, and makes the report show which code and software version produced it.

**Done when**
- [ ] Governing results and envelopes match between Core, tables, plots, report and CLI
- [ ] Reports include every required section, figure and intermediate calculation
- [ ] Reports show code editions and the software version
- [ ] Bill of materials quantities match the actual design

**Issues:** RES-01 Report sections and figures · RES-03 Governing results and envelopes · RES-04 Report terminology and traceability · RES-06 Report title page and signatures · RES-08 Intermediate calculations and error handling · RES-10 Bill of materials

---

## EP-11 · Verify 3D geometry, the viewer and CAD/BIM export
Fields: team=3D CAD & BIM | workstream=3D Geometry Generation | priority=Medium

The 3D model and the exported files have to match the design. This epic fixes the viewer's memory and scale problems, adds camber and segmented members to the model, and checks IFC export geometry and metadata.

**Done when**
- [ ] Repeated designs don't leak memory in the Desktop CAD view
- [ ] Geometry scale, refresh and controls work correctly
- [ ] Camber, segmented girders, diaphragms and connections appear in 3D and drawings
- [ ] IFC export geometry, units and metadata match the design data

**Issues:** CAD-01 CAD memory on repeated design · CAD-02 CAD and plot controls · CAD-03 Geometry scale and refresh · CAD-06 Camber in 3D and drawings · CAD-07 Segmented girders and connections in CAD · RES-12 IFC export

---

## EP-12 · Fix release-critical Desktop problems
Fields: team=Desktop UI & 2D Graphics | workstream=Desktop UI & UX | priority=High

These are the Desktop problems that stop a release: lost inputs, analysis that can't be stopped, results that aren't shown, unclear errors. This epic fixes them and checks the 2D drawings independently of the 3D view.

**Done when**
- [ ] Defaults, draft inputs and saved projects behave correctly
- [ ] Stop Analysis works and shows the right status
- [ ] The Output Dock shows construction stages and governing checks
- [ ] Input errors are clear and point to the field
- [ ] 2D plan and cross-section drawings are checked against the design

**Issues:** UI-01 Basic Inputs wording · UI-02 Stop Analysis · UI-03 Transverse member status in logger · UI-04 Defaults and saved state · UI-06 Reinforcement and safety factor inputs · UI-09 Analysis and Design Details window · UI-12 Construction stages in Output Dock · UI-13 Validation feedback · CAD-10 Drawing layouts

---

## EP-13 · Reliable installers and CI quality gates
Fields: team=Packaging & Release Engineering | workstream=CI/CD & Release Management | priority=Medium

A release is only as good as the build people install. This epic fixes the installer problems, locks dependencies so builds are repeatable, and makes the tests run on every pull request.

**Done when**
- [ ] The installer downloads and installs on restricted laptops
- [ ] Dependencies are locked, and release builds are immutable with a manifest
- [ ] Core and Desktop tests run in GitHub Actions on every pull request

**Issues:** REL-01 Installer download and restricted laptops · REL-04 Locked dependencies and immutable builds · QA-03 Tests in GitHub Actions

---

## EP-14 · Run analysis and design from the command line
Fields: team=Core Architecture & CLI | workstream=CLI | priority=High

Engineers and our own tests need to run OsdagBridge without the GUI. This epic delivers a CLI that gives the same results and reports as the Desktop app.

**Done when**
- [ ] Analysis and design run from the CLI with a documented result format
- [ ] CLI reports include CAD images and plots
- [ ] CLI and Desktop give the same results for the same saved input

**Issues:** CLI-01 CAD and plots in CLI reports · CLI-02 GUI-independent CLI · CLI-04 CLI and Desktop consistency

---

## EP-15 · Consolidate branches and fix release-critical architecture
Fields: team=Core Architecture & CLI | workstream=Core Architecture & Integration | priority=Medium

Work is spread across `main`, `dev` and several temporary branches, and parts of Core still depend on the GUI. This epic agrees the branch strategy, brings the branches together, and separates the engineering core from the interface.

**Done when**
- [ ] The branch strategy is agreed and written down
- [ ] `main`, `dev` and temporary branches are reconciled
- [ ] Core runs without importing GUI code

**Issues:** ARC-01 Separate Core from the GUI

---

## EP-16 · Complete the web bridge-design workflow
Fields: team=Web Development | workstream=Web Frontend | priority=High

The web app (FastAPI, React, Three.js) exists but doesn't yet run a real, verified analysis and design. This epic connects it, aligns its inputs with Core, and adds tests and a deployment check.

**Done when**
- [ ] The web app runs real analysis and design through Core
- [ ] Web inputs use the same units, schema and validation as Core
- [ ] API and browser tests run automatically
- [ ] Deployment is checked, and the backend choice (FastAPI or Django) is recorded

**Issues:** WEB-01 Real analysis and design workflow · WEB-02 Units, schema and validation · WEB-03 Deployment and readiness · WEB-04 API and browser tests

---

## EP-17 · Release documentation and website
Fields: team=Website & Documentation | workstream=Documentation & Training | priority=Medium

What the website and release notes say must match what we've actually verified. This epic completes the user, installation, CLI and developer documentation and brings the website and downloads in line.

**Done when**
- [ ] User, installation, CLI and release documentation is published
- [ ] The website has a working feedback channel
- [ ] The developer guide and architecture description are published
- [ ] Release notes and the website only claim approved capabilities, with known limitations listed

**Issues:** DOC-01 User, installation, CLI and release docs · DOC-03 Website and feedback · DOC-04 Developer guide and architecture

---

## EP-18 · First training programme
Fields: team=Website & Documentation | workstream=Documentation & Training | priority=Medium

We're running workshops and STTPs from February. This epic prepares the training material, exercises and videos, using only verified examples.

**Done when**
- [ ] Training material, hands-on exercises and videos are ready, built on verified examples
- [ ] STTP and workshop dates and formats are planned

**Issues:** TRN-01 Training materials, exercises and videos · TRN-03 Plan STTPs and workshops
