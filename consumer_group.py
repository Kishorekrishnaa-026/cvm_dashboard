import redis

def create_consumer_group(rc: redis.Redis, stream_name, group_name,id="$",mkstream=True):
    if stream_name not in rc.keys():
        raise ValueError(f"Invalid Stream Name or Stream does not exist for {stream_name}")

    groups_info = rc.xinfo_groups(stream_name)
    groups = [group_info['name'] for group_info in groups_info]
    if len(groups) == 0 or group_name not in groups:
        grp = rc.xgroup_create(name=stream_name,groupname=group_name,id=id,mkstream=mkstream)
        assert grp == True
        print(f"Consumer Group with the name {group_name} created successfully for the stream {stream_name}")
    else:
        print(f"Consumer Group with the name {group_name} already exists for the stream {stream_name}")

    return