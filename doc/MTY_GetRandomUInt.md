Generate a random unsigned integer within a range.  

```C  
uint32_t MTY_GetRandomUInt(
    uint32_t minVal,
    uint32_t maxVal
);
```  
## Parameters  
**`minVal` (`uint32_t`)**  

Low of the random range, inclusive.  
###  
**`maxVal` (`uint32_t`)**  

High end of the random range, exclusive.  
###  
## Return value  
**`uint32_t`**  

If `maxVal <= minVal`, `minVal` is returned.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

