"""Transcribe la voz YA editada (work/voz.wav del motor) con tiempos por palabra: python motor/transcribir.py voz.wav
Modelo: Whisper small (CTranslate2) desde npm, @skillninja/shortmovie-telop-model-p0..p3 1.0.0 (Hugging Face está bloqueado).
Se baja a /tmp/whisper_small la primera vez. Requiere: pip install --break-system-packages faster-whisper"""
import subprocess, sys, os, glob, numpy as np
D = '/tmp/whisper_small'; SHA = 'ca732cb1379efc49417d028465f543d83a39de2c61f3027678de103dc404ce73'


def modelo():
    if not os.path.exists(D + '/model.bin'):
        import hashlib
        os.makedirs(D, exist_ok=True); data = b''
        for i in range(4):
            x = f'{D}/p{i}'; os.makedirs(x, exist_ok=True)
            subprocess.run(['npm', 'pack', '--ignore-scripts', f'@skillninja/shortmovie-telop-model-p{i}@1.0.0'], cwd=x, check=True, capture_output=True)
            subprocess.run(['tar', 'xzf', glob.glob(x + '/*.tgz')[0], '-C', x], check=True)
            data += open(f'{x}/package/model.bin.part{i}', 'rb').read()
        assert hashlib.sha256(data).hexdigest() == SHA, 'modelo distinto al verificado'
        for f in ('config', 'tokenizer', 'vocabulary', 'preprocessor_config'):
            os.replace(f'{D}/p0/package/{f}.json', f'{D}/{f}.json')
        open(D + '/model.bin', 'wb').write(data)
    from faster_whisper import WhisperModel
    return WhisperModel(D, device='cpu', compute_type='int8')


if __name__ == '__main__':
    m = modelo()
    for f in sys.argv[1:]:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, np.float32)
        seg, _ = m.transcribe(x, language='es', word_timestamps=True, beam_size=5)
        print('==', f); print(' '.join(f'{w.start:.2f}:{w.word.strip()}' for g in seg for w in g.words))
