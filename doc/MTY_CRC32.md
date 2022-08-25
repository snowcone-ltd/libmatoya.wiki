CRC32 checksum.  

This CRC32 implementation uses the reverse polynomial `0xEDB88320`.  

```C  
uint32_t MTY_CRC32(
    uint32_t     crc,
    const void * buf,
    size_t       size
);
```  
## Parameters  
**`crc` (`uint32_t`)**  

CRC32 seed value.  
###  
**`buf` (`const void *`)**  

Input buffer.  
###  
**`size` (`size_t`)**  

Size in bytes of `buf`.  
###  
## Return value  
**`uint32_t`**  

CRC32 checksum.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

