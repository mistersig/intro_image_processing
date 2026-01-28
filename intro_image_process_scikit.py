"""
Purposes 
Visualization
Image sharpening & restoration 
image retreieval 
Measurement of pattern 
Image recognition 

scikit-image
ML and out of the box algorithms

"""

def show_image(image, title="Image", cmap="gray" ):
plt.imshow(image, cmap=cmap_type)
plt.title(title)
plt.axis("off")
plt.show()

show_image(graysclae)
np.shape(coins_image)

#### ==============================================================

## RGB to grayscale

# Import the modules from skimage
from skimage import data, color

# Load the rocket image
rocket = data.rocket()

# Convert the image to grayscale
gray_scaled_rocket = color.rgb2gray(rocket) 

# Show the original image
show_image(rocket, 'Original RGB image')

# Show the grayscale image
show_image(gray_scaled_rocket, 'Grayscale image')


#### ==============================================================
#### NumPy for Images

madrid_image = plt.imread("/marid.jpeg")
# Numpy ndarrays
type(madrid_image)

### Red, GReen, Blue

red = show_image[:,:, 0]
green = show_image[:,:, 1]
blue = show_image[:,:, 2]


plt.imshow(red, cmap="gray")

plt.title("Red")
plt.axis("off")
plt.show()


madrid_image.shape
## three outputs height, width, Layers

madrid_image.size
## num ber of pixels

### flip image vertically
np.flipud(madrid_image)
### horizontal 
np.fliplr(madrid_image)


#### histograms for all rgb color images for each channels. 
## Applications of histograms: analysis, thresholding, brightness and contrasts, equalize an image

# Matplotlib has histogram 

## red color of the image
red = show_image[:,:, 0]

## obtain the red histogram 
## follow up with why ravel? ravel flattens to the original array
## bins from 0 to 255 so we pass 256
plt.hist(red.ravel(), bins=256)
plt.title("Blue Histogram")
plt.show()


##exercise
# Flip the image vertically
seville_vertical_flip = np.flipud(flipped_seville)

# Flip the image horizontally
seville_horizontal_flip = np.fliplr(seville_vertical_flip)

# Show the resulting image
show_image(seville_horizontal_flip, 'Seville')


## histograms
# Obtain the red channel
red_channel = image[:, :, 0]

# Plot the red histogram with bins in a range of 256
plt.hist(red_channel.ravel(), bins=256)

# Set title and show
plt.title('Red Histogram')
plt.show()


#### ==============================================================
### Thresholding
"""Partitioning an image into a foreground and background by making it black and white. 
Why do so by setting each pixel to:

255(white) if pixel > threshold:

Simplest method of image segmentation 
Isolate objectsL object, face detection 

Works great in greyscale image 

"""

#obtain the optimal threshold value
thresh = 127 ## half way of 256

## apply thresholding to the image 

binary = image > thresh

## show the original and thresholded

###INVERTED THRESHOLDING
thresh = 127 ## half way of 256

## apply thresholding to the image 

invested_binary = image <=  thresh

## Categories: GLOBAL or HISTOGRAM based good for uniform backgrounds. 
## local or advative for uneven background illumination 
## More algorithim 

from skimage.filters import try_all_threshold

#obtain all resulting images 
fig, ax = try_all_threshold(image, verbose=False)

##Optimal thresh value 
##Globsal 
##uniform bckground 
from skimage.filters import threshold_otsu

thresh = threshold_otsu(image)

binary_global = image > thresh



##Optimal thresh value 
## local  
## unevenbackground
from skimage.filters import threshold_local

## set local neighborhoods | meaning set the block size to 35 
block_size = 35
##offset is a constant subtracted from the mean of blocks 
## to calculate the local threshold value. 
local_thresh = threshold_local(image, block_size, offset=10)


binary_global = image > local_thresh


























