<!-- Show commands for 10.1 Physical: The Data That Crossed the Border. The chapter names them; Appendix C prints them from here. -->

```
layer10# show regulatory-domain
! Which jurisdictions do we operate in? Where are our offices, staff, and customers?
! Whose data is this? Where are those people?
! Which organization controls this data, and where is it established?
```

```
layer10# show data-location
! Where is this data stored? Primary, replicas, backups, archives?
! Where is it processed? Where are the people who can access it?
! Which vendors and sub-processors touch it, and where are they?
```

```
layer10# traceroute <dataset>
! Follow the underlay: logs, monitoring, support tickets, analytics, exports, sync jobs.
! Where does a copy of this data go that isn't on the diagram?
! Who added that path, and does privacy know it exists?
```
