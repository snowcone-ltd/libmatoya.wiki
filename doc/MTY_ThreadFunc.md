Function that is executed on a thread.  

```C  
typedef void *(*MTY_ThreadFunc)(
    void * opaque
);
```  
## Parameters  
**`opaque` (`void *`)**  

Pointer set via [`MTY_ThreadCreate`](MTY_ThreadCreate) or [`MTY_ThreadDetach`](MTY_ThreadDetach).  
###  
## Return value  
**`void *`**  

An opaque pointer that gets returned by [`MTY_ThreadDestroy`](MTY_ThreadDestroy) if the thread has not been run as detached.  
## See also  
[Module: Thread](Thread)  

