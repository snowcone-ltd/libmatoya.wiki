Get the `int16_t` value from an `MTY_JSON` number.  

```C  
bool MTY_JSONInt16(
    const MTY_JSON * json,
    int16_t *        value
);
```  
## Parameters  
**`json` (`const MTY_JSON *`)**  

An `MTY_JSON` number.  
###  
**`value` (`int16_t *`)**  

The `int16_t` value from `json`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` if the type of `json` is not [`MTY_JSON_NUMBER`](MTY_JSONType).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: JSON](JSON)  

