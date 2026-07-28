from databricks.sdk import WorkspaceClient

w = WorkspaceClient(profile="SDK")

me = w.current_user.me()
print(f"Hello {me.user_name}")