# Measure the distance from the top of the trash can to the ground
def measure_internal_height():
    return 32  # sample for testing, will be determined by sensor in real implementation


# Check if the intenal bin is in place.  This will use a hall effect sensor in real implementation
def internal_bin_in_place():
    return (
        True  # sample for testing, will be determined by sensor in real implementation
    )


# Check if a bag is in place
internalBinHeightCm = 20  # internal bin hight in inches
currentDistanceCm = measure_internal_height()

percentFullNotificationThreshold = 75

isBagInPlace = False
trashBagFull = False
isBinInPlace = False

percentageFull: float = 0.0

# check if the bin is in place
isBinInPlace = internal_bin_in_place()


# if the measured internal height is < internalBinDistance, we know something is in the bin
if currentDistanceCm < internalBinHeightCm:
    isBagInPlace = True

# Measure the percent full
percentageFull = currentDistanceCm * 100 / internalBinHeightCm

# notifications:

# full notification
if percentageFull > percentFullNotificationThreshold:
    print("the bag is full")
