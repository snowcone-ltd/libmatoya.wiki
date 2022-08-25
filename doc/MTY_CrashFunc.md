Function called when the process is about to terminate.  

```C  
typedef void (*MTY_CrashFunc)(
    bool   forced,
    void * opaque
);
```  
## Parameters  
**`forced` (`bool`)**  

The user intentionally forced termination.  
###  
**`opaque` (`void *`)**  

Pointer set via [`MTY_SetCrashFunc`](MTY_SetCrashFunc).  
###  
## See also  
[Module: System](System)  

