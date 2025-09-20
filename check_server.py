import urllib.request
import json
import time

print('Checking if server is running...')
try:
    req = urllib.request.Request('http://127.0.0.1:5000/', headers={'User-Agent': 'Test'})
    with urllib.request.urlopen(req, timeout=5) as response:
        print('✅ Server is running')
        print('Testing search endpoint with 1 query...')
        data = json.dumps({'query': 'test', 'num_queries': 1}).encode('utf-8')
        req2 = urllib.request.Request('http://127.0.0.1:5000/search', data=data, headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req2, timeout=60) as response2:
            result = json.loads(response2.read().decode('utf-8'))
            print('✅ Search endpoint responded')
            print('Response keys:', list(result.keys()))
            print('Videos count:', len(result.get('videos', [])))
            print('Unique comments:', result.get('unique_comments', 0))
except Exception as e:
    print('❌ Error:', e)