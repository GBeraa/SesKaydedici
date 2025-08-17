import sounddevice
from scipy.io.wavfile import write
import numpy as np

frekans = 44100
print(sounddevice.query_devices())
mikrofon=int((input("kullanilacak ses kaynaginin numarasini giriniz:")))

sounddevice.default.device = mikrofon

sure = int(input("Kac saniye kayit almak istersin :"))
ses_kaydedici = sounddevice.rec(int(sure * frekans), samplerate=frekans, channels=1, dtype='float64')
sounddevice.wait()

ses_kaydedici_int = np.int16(ses_kaydedici * 32767)#scipy.io.wavfile.write  int16 tipinde veri bekler ondan donusum yaptik
write("sesCiktisi.wav", frekans, ses_kaydedici_int)
print("islem tamam dosyayi kontrol et")