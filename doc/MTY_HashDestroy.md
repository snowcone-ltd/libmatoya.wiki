Destroy an `MTY_Hash`.  

```C  
void MTY_HashDestroy(
    MTY_Hash **  hash,
    MTY_FreeFunc freeFunc
);
```  
## Parameters  
**`hash` (`MTY_Hash **`)**  

Passed by reference and set to `NULL` after being destroyed.  
###  
**`freeFunc` ([`MTY_FreeFunc`](MTY_FreeFunc))**  

Function called on each remaining value in the hash to give you the opportunity to free resources. This may be `NULL` if it is unnecessary.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Struct](Struct)  

