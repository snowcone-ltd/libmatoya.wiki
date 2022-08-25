Pop a pointer allocated by the caller from a queue.  

```C  
bool MTY_QueuePopPtr(
    MTY_Queue * ctx,
    int32_t     timeout,
    void **     opaque,
    size_t *    size
);
```  
## Parameters  
**`ctx` (`MTY_Queue *`)**  

An `MTY_Queue`.  
###  
**`timeout` (`int32_t`)**  

Time to wait in milliseconds for the next pointer to become available. A negative value will not timeout.  
###  
**`opaque` (`void **`)**  

Reference to a pointer set via [`MTY_QueuePushPtr`](MTY_QueuePushPtr).  
###  
**`size` (`size_t *`)**  

Set to the `size` passed to [`MTY_QueuePushPtr`](MTY_QueuePushPtr). May be `NULL`.  
###  
## Return value  
**`bool`**  

Returns `true` if an `opaque` was successfully popped from the queue, otherwise `false` on timeout.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Struct](Struct)  

