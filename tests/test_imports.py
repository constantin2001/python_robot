print("Testing imports...\n")

try:
    from kortex_api.TCPTransport import TCPTransport
    print("✓ TCPTransport OK")
except Exception as e:
    print("✗ TCPTransport FAILED:", e)

try:
    from kortex_api.RouterClient import RouterClient
    print("✓ RouterClient OK")
except Exception as e:
    print("✗ RouterClient FAILED:", e)

try:
    from kortex_api.SessionManager import SessionManager
    print("✓ SessionManager OK")
except Exception as e:
    print("✗ SessionManager FAILED:", e)

try:
    from kortex_api.autogen.client_stubs.BaseClientRpc import BaseClient
    print("✓ BaseClient OK")
except Exception as e:
    print("✗ BaseClient FAILED:", e)

try:
    from kortex_api.autogen.messages import Base_pb2, Session_pb2
    print("✓ Base_pb2 & Session_pb2 OK")
except Exception as e:
    print("✗ Protobuf imports FAILED:", e)

print("\nDone.")