Runs a loop while also allowing the OS's event loop to continue to run.  

This function only matters when targeting the Web. If a regular `while` loop is used to block a thread, under the hood the `Worker` that is executing the WebAssembly will be blocked and can not process the JavaScript event loop. This means that the `Worker` can not communicate with the main thread via `postMessage`, and most importantly can not perform deferred cleanup via the event loop, causing memory leaks.  

```C  
void MTY_RunAndYield(
    MTY_IterFunc iter,
    void *       opaque
);
```  
## Parameters  
**`iter` ([`MTY_IterFunc`](MTY_IterFunc))**  

Function called in a loop until it returns `false`.  
###  
**`opaque` (`void *`)**  

Pointer passed to each call to `iter`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

