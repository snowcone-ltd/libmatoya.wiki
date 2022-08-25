Wait for a waitable object to be signaled with a timeout.  

If [`MTY_WaitableSignal`](MTY_WaitableSignal) is called on the waitable object, this function will return `true` for the next thread that calls this function, even if the signal happens while the waitable object is not actively waiting. If multiple threads are waiting on the waitable object, exactly one thread will become unblocked and return `true`, the others will continue waiting.  

```C  
bool MTY_WaitableWait(
    MTY_Waitable * ctx,
    int32_t        timeout
);
```  
## Parameters  
**`ctx` (`MTY_Waitable *`)**  

An `MTY_Waitable` object.  
###  
**`timeout` (`int32_t`)**  

Time to wait in milliseconds for the waitable object to be signaled. A negative value will not timeout.  
###  
## Return value  
**`bool`**  

If signaled, returns `true`, otherwise `false` on timeout.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Thread](Thread)  

