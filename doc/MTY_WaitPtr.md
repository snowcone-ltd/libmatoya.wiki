Wait until signaled by the main JavaScript thread. Web only.  

When providing a `userEnv` argument to the [`MTY_Start`](Building#building-for-the-web) JavaScript function, it may become necessary to have the WebAssembly thread wait while running asynchronous code in JavaScript. All functions supplied via the `userEnv` argument will always run on the main JavaScript thread which is not allowed to block in any way. These functions should call [`MTY_SignalPtr`](Building#building-for-the-web) when done with their asynchronous operations on a `sync` variable, which will then unblock the WebAssembly side waiting with [`MTY_WaitPtr`](MTY_WaitPtr).  

```C  
void MTY_WaitPtr(
    int32_t * sync
);
```  
## Parameters  
**`sync` (`int32_t *`)**  

Pointer to arbitrary shared memory.  
###  
## Platform support  
<img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

