import urllib.request
import json
try:
    data = json.dumps({'query': 'test', 'num_queries': 1}).encode('utf-8')
    req = urllib.request.Request('http://127.0.0.1:5000/search', data=data, headers={'Content-Type': 'application/json'})
    print('Testing with 1 query (should be stable)...')
    with urllib.request.urlopen(req, timeout=120) as response:
        result = json.loads(response.read().decode('utf-8'))
        print('✅ Success! Response received')
        print('Videos found:', len(result.get('videos', [])))
        print('Unique comments:', result.get('unique_comments', 0))
        print('Processing time:', result.get('latency_seconds', 'N/A'), 'seconds')
except Exception as e:
    print('❌ Error:', str(e)[:150])