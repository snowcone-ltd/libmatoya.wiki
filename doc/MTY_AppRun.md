Run the app and begin executing its [`MTY_AppFunc`](MTY_AppFunc) and [`MTY_EventFunc`](MTY_EventFunc).  

This function will block until your [`MTY_AppFunc`](MTY_AppFunc) returns `false`. It should be run on the main thread. Internally, it polls for messages from the OS, dispatches events to your [`MTY_EventFunc`](MTY_EventFunc), and performs internal state management for the `MTY_App` object as a whole.  

```C  
void MTY_AppRun(
    MTY_App * ctx
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

