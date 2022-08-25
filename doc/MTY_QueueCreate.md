Create an `MTY_Queue` for thread safe serialization.  

The queue is a multi-producer single-consumer style queue, meaning multiple threads can submit to the queue safely, but only a single thread can pop from it.  

```C  
MTY_Queue *MTY_QueueCreate(
    uint32_t len,
    size_t   bufSize
);
```  
## Parameters  
**`len` (`uint32_t`)**  

The number of buffers in the queue.  
###  
**`bufSize` (`size_t`)**  

The preallocated size of each buffer in the queue. If only pushing via [`MTY_QueuePushPtr`](MTY_QueuePushPtr), this can be set to 0.  
###  
## Return value  
**`MTY_Queue *`**  

The returned `MTY_Queue` must be destroyed with [`MTY_QueueDestroy`](MTY_QueueDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Struct](Struct)  

