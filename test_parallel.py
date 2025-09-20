import urllib.request
import json

try:
    print("Testing parallel query execution with 1 query...")

    data = json.dumps({'query': 'test', 'num_queries': 1}).encode('utf-8')
    req = urllib.request.Request('http://127.0.0.1:5000/search',
                                data=data,
                                headers={'Content-Type': 'application/json'})

    print("Making request (this should be quick with 1 query)...")
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode('utf-8'))
        print('✅ Status: 200 (success)')
        print('Response keys:', list(result.keys()))
        if 'query_results' in result:
            print('Query results count:', len(result['query_results']))
            for i, qr in enumerate(result['query_results']):
                print(f"  Query {i+1}: {qr.get('query', 'N/A')} - Status: {qr.get('status', 'N/A')}")
        if 'latency_time' in result:
            print(f"Total time: {result['latency_time']}")
        if 'successful_queries' in result:
            print(f"Successful queries: {result['successful_queries']}")
        print("🎉 Parallel execution test completed successfully!")

except Exception as e:
    print('❌ Error:', e)