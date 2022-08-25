Function called for each event sent to the app.  

```C  
typedef void (*MTY_EventFunc)(
    const MTY_Event * evt,
    void *            opaque
);
```  
## Parameters  
**`evt` ([`const MTY_Event *`](MTY_Event))**  

The [`MTY_Event`](MTY_Event) received by the app.  
###  
**`opaque` (`void *`)**  

Pointer set via [`MTY_AppCreate`](MTY_AppCreate).  
###  
## See also  
[Module: App](App)  

