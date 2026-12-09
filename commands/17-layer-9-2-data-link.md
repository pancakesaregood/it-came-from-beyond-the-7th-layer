<!-- Show commands for 9.2 Data Link: The Thing in the Handoff. The chapter names them; Appendix C prints them from here. -->

```
layer9# show vlan brief
! Who's actually on which team, as opposed to the org chart?
! What does each team own? Is anything owned by no one?
! What gets broadcast inside my team that the next team needs?
```

```
layer9# show ip ospf neighbor
! Which teams do we hand work to, and receive work from?
! Which of those handoffs reliably complete, and which keep bouncing?
! What mode are we supposed to be in with each team? Do they agree?
```

```
layer9# diff handoff-spec <team-a> <team-b>
! What does my team think a complete request looks like?
! What does their team think? Has anyone ever written either down?
! Who's quietly filling in the gaps?
```
