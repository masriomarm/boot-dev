def get_follower_prediction(follower_count, influencer_type, num_months):
    r = None
    match influencer_type:
        case "fitness":
            r = 4
        case "cosmetic":
            r = 3
        case _:
            r = 2
    ret = follower_count * (r ** num_months)
    return ret
