def get_avg_brand_followers(all_handles, brand_name):
    count = 0
    total = 0
    for influencer in all_handles:
        total += 1
        for handle in influencer:
            if brand_name in handle:
                count += 1
    return count / total
