Check if a buffer is a TLS 1.2 or DTLS 1.2 application data message.  

```C  
bool MTY_IsTLSApplicationData(
    const void * buf,
    size_t       size
);
```  
## Parameters  
**`buf` (`const void *`)**  

Input buffer.  
###  
**`size` (`size_t`)**  

Size in bytes of `buf`.  
###  
## Return value  
**`bool`**  

Buffer is a TLS 1.2 or DTLS 1.2 application data message.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: TLS](TLS)  

