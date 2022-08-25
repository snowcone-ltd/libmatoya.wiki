Present all pending draw operations.  

```C  
void MTY_WindowPresent(
    MTY_App *  app,
    MTY_Window window,
    uint32_t   numFrames
);
```  
## Parameters  
**`app` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`window` ([`MTY_Window`](App#basic-typedefs))**  

An [`MTY_Window`](App#basic-typedefs).  
###  
**`numFrames` (`uint32_t`)**  

The number of frames to wait before presenting, otherwise known as the swap interval. Specifying 0 frames means do not wait, 1 means the next frame, and so on.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

