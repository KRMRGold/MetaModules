--------------------------- MODULE Workflow ---------------------------
EXTENDS Naturals, FiniteSets

CONSTANT MaxRevision, Fault
VARIABLES stage, rev, reviewed, tested, result, critical, waived,
          maintained, paused, failed, authorized
vars == <<stage, rev, reviewed, tested, result, critical, waived,
          maintained, paused, failed, authorized>>

Init ==
    /\ stage = 0 /\ rev = 0
    /\ reviewed = 0 /\ tested = 0 /\ maintained = 0
    /\ result = "none" /\ critical \in BOOLEAN /\ waived = FALSE
    /\ paused = FALSE /\ failed = {} /\ authorized = FALSE

Design == /\ ~paused /\ stage \in 0..2
          /\ stage' = stage + 1
          /\ UNCHANGED <<rev, reviewed, tested, result, critical, waived,
                         maintained, paused, failed, authorized>>

Authorize == /\ ~paused /\ stage = 3 /\ ~authorized /\ Fault # "deadlock"
             /\ authorized' = TRUE /\ UNCHANGED <<stage, rev, reviewed,
                tested, result, critical, waived, maintained, paused, failed>>

Build == /\ ~paused /\ stage = 3 /\ (authorized \/ Fault = "skip_auth") /\ rev < MaxRevision
         /\ stage' = 4 /\ rev' = rev + 1
         /\ reviewed' = 0 /\ tested' = 0 /\ result' = "none"
         /\ waived' = FALSE /\ maintained' = 0
         /\ UNCHANGED <<critical, paused, failed, authorized>>

CandidateReady == /\ ~paused /\ stage = 4 /\ stage' = (IF Fault = "skip_review" THEN 6 ELSE 5)
                  /\ UNCHANGED <<rev, reviewed, tested, result, critical,
                                 waived, maintained, paused, failed, authorized>>

Review == /\ ~paused /\ stage = 5
          /\ stage' = 6 /\ reviewed' = rev
          /\ UNCHANGED <<rev, tested, result, critical, waived, maintained,
                         paused, failed, authorized>>

Test ==
    /\ ~paused /\ stage = 6
    /\ stage' = 7 /\ tested' = rev
    /\ result' \in {"pass", "fail", "blocked", "not_run"}
    /\ waived' = FALSE
    /\ failed' = IF result' = "fail" THEN failed \cup {rev} ELSE failed
    /\ UNCHANGED <<rev, reviewed, critical, maintained, paused, authorized>>

Waive == /\ ~paused /\ stage = 7 /\ result \in {"blocked", "not_run"}
         /\ ~waived /\ waived' = TRUE
         /\ UNCHANGED <<stage, rev, reviewed, tested, result, critical,
                        maintained, paused, failed, authorized>>

EvidenceOK == /\ rev > 0 /\ reviewed = rev /\ tested = rev
              /\ (result = "pass" \/
                    (result \in {"blocked", "not_run"} /\ (~critical \/ waived)))

Gate == /\ ~paused /\ stage = 7
        /\ IF Fault = "stale" THEN
                (result = "pass" \/ (result \in {"blocked", "not_run"} /\ (~critical \/ waived)))
            ELSE IF Fault = "blocked" THEN
                /\ reviewed = rev /\ tested = rev /\ result # "fail"
            ELSE EvidenceOK
        /\ stage' = 9
        /\ UNCHANGED <<rev, reviewed, tested, result, critical, waived,
                       maintained, paused, failed, authorized>>

Reject == /\ ~paused /\ stage = 7 /\ result = "fail"
          /\ stage' = 8
          /\ UNCHANGED <<rev, reviewed, tested, result, critical, waived,
                         maintained, paused, failed, authorized>>

Repair == /\ ~paused /\ stage = 8 /\ rev < MaxRevision
          /\ stage' \in {2,3}
          /\ authorized' = FALSE
          /\ UNCHANGED <<rev, reviewed, tested, result, critical, waived,
                         maintained, paused, failed>>

Maintain == /\ ~paused /\ stage = 9 /\ maintained # rev
            /\ maintained' = rev
            /\ UNCHANGED <<stage, rev, reviewed, tested, result, critical,
                           waived, paused, failed, authorized>>

Accept == /\ ~paused /\ stage = 9 /\ maintained = rev
          /\ stage' = 10
          /\ UNCHANGED <<rev, reviewed, tested, result, critical, waived,
                         maintained, paused, failed, authorized>>

Pause == /\ ~paused /\ stage < 10 /\ ~(Fault = "deadlock" /\ stage = 3) /\ paused' = TRUE
         /\ UNCHANGED <<stage, rev, reviewed, tested, result, critical,
                        waived, maintained, failed, authorized>>

Resume == /\ paused /\ paused' = FALSE
          /\ UNCHANGED <<stage, rev, reviewed, tested, result, critical,
                         waived, maintained, failed, authorized>>

\* An external edit during a pause invalidates revision-bound evidence.
Drift == /\ paused /\ stage \in 4..9 /\ rev < MaxRevision
         /\ rev' = rev + 1
         /\ IF Fault = "stale" THEN
              UNCHANGED <<stage, reviewed, tested, result, waived, maintained>>
            ELSE /\ stage' = 5 /\ reviewed' = 0 /\ tested' = 0
                 /\ result' = "none" /\ waived' = FALSE /\ maintained' = 0
         /\ UNCHANGED <<critical, paused, failed, authorized>>

\* Explicit terminal/wait states; no claim of eventual human authorization.
Wait == /\ (stage = 10 \/ (stage = 8 /\ rev = MaxRevision))
        /\ UNCHANGED vars

Next == Design \/ Authorize \/ Build \/ CandidateReady \/ Review \/ Test
        \/ Waive \/ Gate \/ Reject \/ Repair \/ Maintain \/ Accept
        \/ Pause \/ Resume \/ Drift \/ Wait

TypeOK == /\ stage \in 0..10 /\ rev \in 0..MaxRevision
          /\ reviewed \in 0..MaxRevision /\ tested \in 0..MaxRevision
          /\ maintained \in 0..MaxRevision
          /\ result \in {"none","pass","fail","blocked","not_run"}
          /\ critical \in BOOLEAN /\ waived \in BOOLEAN /\ paused \in BOOLEAN
          /\ authorized \in BOOLEAN /\ failed \subseteq 1..MaxRevision

AcceptanceEvidence == stage \in {9,10} => EvidenceOK
ReviewBeforeTest == stage \in {6,7,9,10} => reviewed = rev
MaintenanceCurrent == stage = 10 => maintained = rev
FailedNeverAccepted == stage \in {9,10} => rev \notin failed
BuildAuthorized == stage \in 4..10 => authorized
NoAcceptedState == stage # 10
=============================================================================
