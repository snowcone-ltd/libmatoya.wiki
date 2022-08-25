Resample 2-channel, 16-bit signed PCM audio.  

```C  
const int16_t *MTY_Resample(
    MTY_Resampler * ctx,
    float           ratio,
    const int16_t * in,
    size_t          inFrames,
    size_t *        outFrames
);
```  
## Parameters  
**`ctx` (`MTY_Resampler *`)**  

An `MTY_Resampler`.  
###  
**`ratio` (`float`)**  

The output sample rate divided by the input sample rate.  
###  
**`in` (`const int16_t *`)**  

Input buffer containing 2-channel, 16-bit signed PCM audio frames.  
###  
**`inFrames` (`size_t`)**  

The number of frames contained in `in`. The number of frames would be the size of `in` in bytes divided by 4.  
###  
**`outFrames` (`size_t *`)**  

Set to the number of frames in the returned buffer.  
###  
## Return value  
**`const int16_t *`**  

Output buffer containing the resampled audio. This pointer remains valid as long as `ctx` is not destroyed.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Audio](Audio)  

