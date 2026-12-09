<!-- Show commands for 9.4 Transport: Escalation From Beyond. The chapter names them; Appendix C prints them from here. -->

```
layer9# show authoritative-source <topic>
! Where's the single source of truth for this? Ticket, calendar, document?
! If the channels disagree, which one wins? Does everyone know that?
! When something changes in chat, who updates the source?
```

```
layer9# show qos markings
! How many of the requests in our queue are marked urgent right now?
! Who sets priority: the requester, or us?
! Is there a written definition of each priority level?
```

```
layer9# show escalation-path <issue>
! If the normal process fails for this at 2 a.m., who gets called?
! Are the names and numbers current?
! Does the person at each step know they're on the path, and what they're allowed to decide?
```

```
layer9# test failover escalation
! When did we last walk through this path for real?
! What broke when we did?
```
