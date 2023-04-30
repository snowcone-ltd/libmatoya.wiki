Function called in a loop by [`MTY_RunAndYield`](MTY_RunAndYield) until it returns `false`.  

```C  
typedef bool (*MTY_IterFunc)(
    void * opaque
);
```  
## Parameters  
**`opaque` (`void *`)**  

Pointer set via [`MTY_RunAndYield`](MTY_RunAndYield).  
###  
## Return value  
**`bool`**  

Return `true` to continue iterating, `false` to break.  
## See also  
[Module: App](App)  

