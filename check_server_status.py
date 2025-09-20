import urllib.request
try:
    req = urllib.request.Request('http://127.0.0.1:5000/', headers={'User-Agent': 'Test'})
    with urllib.request.urlopen(req, timeout=5) as response:
        print('✅ Server is still running')
except Exception as e:
    print('❌ Server not responding:', str(e)[:100])