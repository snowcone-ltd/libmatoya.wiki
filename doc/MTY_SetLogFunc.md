Set a function to receive log messages.  

This function is set globally.  

```C  
void MTY_SetLogFunc(
    MTY_LogFunc func,
    void *      opaque
);
```  
## Parameters  
**`func` ([`MTY_LogFunc`](MTY_LogFunc))**  

Function called when a new log message is available. Set to `NULL` to remove a previously set `func`.  
###  
**`opaque` (`void *`)**  

Passed to `func` when it is called.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Log](Log)  

