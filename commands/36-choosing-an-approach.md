<!-- Show commands for Choose Your Weapon. The chapter names them; Appendix C prints them from here. -->

```
stack# show pdu detail <thing>
! What did this look like at each sublayer?
! Which header is causing the trouble: tone, source, priority, scope?
```

```
stack# decap <pdu>
! Strip the outer header. What's the Directive inside?
! Strip that. Is there a Rule inside, or several payloads with different sources?
! What's the innermost purpose, and does everyone actually agree with it?
```
