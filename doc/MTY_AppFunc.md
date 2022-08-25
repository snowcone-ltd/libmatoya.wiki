Function called once per message cycle.  

A "message cycle" can be thought of as one iteration through all of the available messages that the OS has accumulated. `libmatoya` loops through each OS level message, fires your [`MTY_EventFunc`](MTY_EventFunc) for each message of interest, then calls this function. By default, this process will repeat with no delay, but one can be added by blocking on [`MTY_WindowPresent`](MTY_WindowPresent) or using [`MTY_AppSetTimeout`](MTY_AppSetTimeout).  

```C  
typedef bool (*MTY_AppFunc)(
    void * opaque
);
```  
## Parameters  
**`opaque` (`void *`)**  

Pointer set via [`MTY_AppCreate`](MTY_AppCreate).  
###  
## Return value  
**`bool`**  

Return `true` to continue running the app, `false` to stop it.  
## See also  
[Module: App](App)  

