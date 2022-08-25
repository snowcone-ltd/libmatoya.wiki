32-bit integer used for atomic operations.  

```C  
typedef struct {
    volatile int32_t value;
} MTY_Atomic32;
```  
## Members  
**`value` (`volatile int32_t`)**  

32-bit value wrapped in a `struct` for alignment.  
###  
## See also  
[Module: Thread](Thread)  

