def get_estimated_spread(audiences_followers):
    ret = 0
    num_followers = len(audiences_followers)
    if num_followers:
        ret = (sum(audiences_followers) / num_followers) * \
            (num_followers ** 1.2)
    return ret
