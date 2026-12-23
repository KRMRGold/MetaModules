--------------------------- MODULE Consent ---------------------------
EXTENDS FiniteSets
CONSTANT Fault
\* Two distinct image requests, one paid tool, one unknown tool, one routine tool,
\* plus a destructive request. IDs denote immutable operation+target identities.
Requests == {"imageA","imageB","paid","unknown","analysis","routine","destroy"}
Forbidden == {"paid","unknown","analysis"}
NeedsApproval == {"imageA","imageB","destroy"}
VARIABLES pending, grants, prepared, backedUp, executed, bad
vars == <<pending, grants, prepared, backedUp, executed, bad>>

Init == /\ pending = {} /\ grants = {} /\ prepared = {}
        /\ backedUp = FALSE /\ executed = {} /\ bad = FALSE

Request(r) == /\ r \notin pending
              /\ pending' = pending \cup {r}
              /\ UNCHANGED <<grants, prepared, backedUp, executed, bad>>

Grant(r) == /\ r \in pending \cap NeedsApproval /\ r \notin grants
            /\ grants' = grants \cup {r}
            /\ UNCHANGED <<pending, prepared, backedUp, executed, bad>>

Revoke(r) == /\ r \in grants /\ grants' = grants \ {r}
             /\ UNCHANGED <<pending, prepared, backedUp, executed, bad>>

Backup == /\ ~backedUp /\ backedUp' = TRUE
          /\ UNCHANGED <<pending, grants, prepared, executed, bad>>

Allowed(r) ==
    /\ r \in pending /\ r \notin Forbidden
    /\ (r \notin NeedsApproval \/ r \in grants)
    /\ (r # "destroy" \/ backedUp)

Prepare(r) == /\ Allowed(r) /\ r \notin prepared
              /\ prepared' = prepared \cup {r}
              /\ UNCHANGED <<pending, grants, backedUp, executed, bad>>

CanExecute(r) ==
    CASE Fault = "cached" -> r \in prepared
      [] Fault = "cross_scope" ->
           \/ (/\ r \in pending /\ r \in {"imageA","imageB"}
               /\ grants \cap {"imageA","imageB"} # {})
           \/ Allowed(r)
      [] Fault = "forbidden" -> Allowed(r) \/ (r \in pending \cap Forbidden)
      [] Fault = "backup" -> Allowed(r) \/ (r = "destroy" /\ r \in pending \cap grants)
      [] OTHER -> Allowed(r)

Execute(r) ==
    /\ CanExecute(r)
    /\ executed' = executed \cup {r}
    /\ bad' = (bad \/ ~Allowed(r))
    /\ pending' = pending \ {r}
    /\ prepared' = prepared \ {r}
    /\ grants' = IF Fault = "replay" THEN grants ELSE grants \ {r}
    /\ UNCHANGED backedUp

Next == Backup \/ \E r \in Requests:
             Request(r) \/ Grant(r) \/ Revoke(r) \/ Prepare(r) \/ Execute(r)

TypeOK == /\ pending \subseteq Requests /\ grants \subseteq NeedsApproval
          /\ prepared \subseteq Requests /\ executed \subseteq Requests
          /\ backedUp \in BOOLEAN /\ bad \in BOOLEAN
SafeExecution == ~bad
ApprovalOwnedByPending == grants \subseteq pending
NoExecution == executed = {}
=============================================================================
