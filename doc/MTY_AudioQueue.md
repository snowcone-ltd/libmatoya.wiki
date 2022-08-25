Queue 16-bit signed PCM audio for playback.  

```C  
void MTY_AudioQueue(
    MTY_Audio *     ctx,
    const int16_t * frames,
    uint32_t        count
);
```  
## Parameters  
**`ctx` (`MTY_Audio *`)**  

An `MTY_Audio` context.  
###  
**`frames` (`const int16_t *`)**  

Buffer containing 16-bit signed PCM audio frames. The number of audio channels is specified during [`MTY_AudioCreate`](MTY_AudioCreate). In the case of 2-channel PCM, one audio frame is two samples, each sample being one channel.  
###  
**`count` (`uint32_t`)**  

The number of frames contained in `frames`. The number of frames would be the size of `frames` in bytes divided by 2 * `channels` specified during [`MTY_AudioCreate`](MTY_AudioCreate).  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Audio](Audio)  

