# Changelog

## First GitHub version

Changes from the original [Hugging Face Space](https://huggingface.co/spaces/aamirk4560/Image-Enhancer):

- Fixed sepia, which turned bright areas dark because values overflowed. It is also much faster.
- Fixed the crash when saving a transparent image as JPEG.
- Font size now works on every computer. Before, it only worked where Arial was installed.
- Phone photos are shown the right way up.
- Added tests.
