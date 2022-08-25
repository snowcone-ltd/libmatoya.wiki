Simple audio playback.  

This is a very minimal interface that assumes 2-channel, 16-bit signed PCM submitted by pushing to a queue.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_AudioCreate](MTY_AudioCreate) | Create an `MTY_Audio` context for playback. |  
| [MTY_AudioDestroy](MTY_AudioDestroy) | Destroy an `MTY_Audio` context. |  
| [MTY_AudioReset](MTY_AudioReset) | Flush the context and reset it as though it was just created. |  
| [MTY_AudioGetQueued](MTY_AudioGetQueued) | Get the number of milliseconds currently queued for playback. |  
| [MTY_AudioQueue](MTY_AudioQueue) | Queue 16-bit signed PCM for playback. |  
