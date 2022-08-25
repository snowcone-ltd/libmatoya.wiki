Run a hash algorithm on a buffer with optional HMAC key.  

```C  
void MTY_CryptoHash(
    MTY_Algorithm algo,
    const void *  input,
    size_t        inputSize,
    const void *  key,
    size_t        keySize,
    void *        output,
    size_t        outputSize
);
```  
## Parameters  
**`algo` ([`MTY_Algorithm`](MTY_Algorithm))**  

Hash algorithm to use.  
###  
**`input` (`const void *`)**  

Input buffer.  
###  
**`inputSize` (`size_t`)**  

Size in bytes of `input`.  
###  
**`key` (`const void *`)**  

HMAC key to use. May be `NULL`, in which case HMAC is not used.  
###  
**`keySize` (`size_t`)**  

Size in bytes of `key`, or 0 if `key` is `NULL`.  
###  
**`output` (`void *`)**  

Output buffer.  
###  
**`outputSize` (`size_t`)**  

Size in bytes of `output`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

