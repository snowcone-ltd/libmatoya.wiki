Create an `MTY_App` that handles input and window creation.  

```C  
MTY_App *MTY_AppCreate(
    MTY_AppFlag   flags,
    MTY_AppFunc   appFunc,
    MTY_EventFunc eventFunc,
    void *        opaque
);
```  
## Parameters  
**`flags` ([`MTY_AppFlag`](MTY_AppFlag))**  

  
###  
**`appFunc` ([`MTY_AppFunc`](MTY_AppFunc))**  

Function called once per message cycle.  
###  
**`eventFunc` ([`MTY_EventFunc`](MTY_EventFunc))**  

Function called once per event fired.  
###  
**`opaque` (`void *`)**  

Your application's top level context, passed to a variety of callbacks in the App module.  
###  
## Return value  
**`MTY_App *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_App` must be destroyed with [`MTY_AppDestroy`](MTY_AppDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

