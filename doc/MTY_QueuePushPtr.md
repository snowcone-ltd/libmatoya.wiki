Push a pointer allocated by the caller to a queue.  

```C  
bool MTY_QueuePushPtr(
    MTY_Queue * ctx,
    void *      opaque,
    size_t      size
);
```  
## Parameters  
**`ctx` (`MTY_Queue *`)**  

An `MTY_Queue`.  
###  
**`opaque` (`void *`)**  

Value you allocated and are responsible for freeing.  
###  
**`size` (`size_t`)**  

Size in bytes of `opaque`. This value is returned by [`MTY_QueuePopPtr`](MTY_QueuePopPtr).  
###  
## Return value  
**`bool`**  

Returns `true` if `opaque` was successfully pushed to the queue, otherwise `false` if there was no input buffer available.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Struct](Struct)  

