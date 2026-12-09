<!-- Show commands for 10.2 Data Link: Who Goes There?. The chapter names them; Appendix C prints them from here. -->

```
layer10# show demarc
! For this system or data, where does our responsibility end?
! Where does the vendor's begin? Where's that written down?
! What does the provider's shared responsibility model actually say?
```

```
layer10# show legal-role <party>
! What role does this party play for this data: controller, processor,
!   custodian, agent, covered entity, business associate, something else?
! What role do we play? Is it the same for every dataset in the system?
! Who confirmed this, and when?
```

```
layer10# show flow-down
! What did our customer contracts require of us for this system?
! Did those requirements make it into our vendor contracts?
! Which attributes got dropped in the redistribution?
```
