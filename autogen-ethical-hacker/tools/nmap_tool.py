def run_nmap(targets):
    import nmap
    nm = nmap.PortScanner()
    results = {}
    for target in targets:
        try:
            # Add a timeout to prevent hanging (30 seconds per host)
            nm.scan(hosts=target, arguments='-sV -Pn', timeout=30)
            results[target] = nm[target]
        except Exception as e:
            results[target] = {'error': str(e)}
    return results
