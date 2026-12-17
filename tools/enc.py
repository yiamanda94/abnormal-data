import sys,json,gzip,os,base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src,dst=sys.argv[1],sys.argv[2];raw=open(src,'rb').read();p=json.loads(raw)
salt=os.urandom(16);iv=os.urandom(12)
key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=150000).derive(b'TTL')
ct=AESGCM(key).encrypt(iv,gzip.compress(raw,9),None)
b=lambda x:base64.b64encode(x).decode()
open(dst,'w').write(json.dumps({'enc':1,'gz':1,'createdAt':p['createdAt'],'salt':b(salt),'iv':b(iv),'data':b(ct)}))
print('data.json',round(os.path.getsize(dst)/1e6,2),'MB')
