Create an `MTY_Audio` context for playback.  

```C  
MTY_Audio *MTY_AudioCreate(
    uint32_t     sampleRate,
    uint32_t     minBuffer,
    uint32_t     maxBuffer,
    uint8_t      channels,
    const char * deviceID,
    bool         fallback
);
```  
## Parameters  
**`sampleRate` (`uint32_t`)**  

Audio sample rate in KHz.  
###  
**`minBuffer` (`uint32_t`)**  

The minimum amount of audio in milliseconds that must be queued before playback begins.  
###  
**`maxBuffer` (`uint32_t`)**  

The maximum amount of audio in milliseconds that can be queued before audio begins getting dropped. The queue will flush to zero, then begin building back towards `minBuffer` again before playback resumes.  
###  
**`channels` (`uint8_t`)**  

Number of audio channels.  
###  
**`deviceID` (`const char *`)**  

Specify a specific audio device for playback, or `NULL` for the default device. Windows only.  
###  
**`fallback` (`bool`)**  

If `deviceID` is not `NULL`, set to `true` to fallback to the default device, or `false` to cause this function to fail and return `NULL`. Windows only.  
###  
## Return value  
**`MTY_Audio *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_Audio` context must be destroyed with [`MTY_AudioDestroy`](MTY_AudioDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Audio](Audio)  

