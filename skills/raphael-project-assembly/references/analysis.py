from statistics import mean


def average(observations):
    return mean(value for value in observations if value is not None)
