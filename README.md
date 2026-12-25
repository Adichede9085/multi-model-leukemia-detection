# Leukemia Detection from Blood-Smear Images

Six deep-learning and ensemble models compared on one task: classifying blood-smear images as benign or as one of three subtypes of acute lymphoblastic leukemia (ALL): early pre-B, pre-B and pro-B.

**Best result:** VGG16 with a frozen ImageNet base classified 96.58% of 1,227 test images correctly.

## Results

Test accuracy on the 1,227 original (unsegmented) test images:

| Model | Test accuracy | Notebook |
|---|---|---|
| VGG16, frozen ImageNet base | **96.58%** | [02_vgg16](notebooks/02_vgg16.ipynb) |
| ResNet50, frozen ImageNet base | 96.50% | [03_resnet50](notebooks/03_resnet50.ipynb) |
| Custom CNN, trained from scratch | 94.05% | [01_custom_cnn](notebooks/01_custom_cnn.ipynb) |
| InceptionV3, frozen ImageNet base | 67.56% | [04_inceptionv3](notebooks/04_inceptionv3.ipynb) |
| Xception, frozen ImageNet base | 65.85% | [05_xception](notebooks/05_xception.ipynb) |

On segmented images, the custom CNN reached 85.49% and ResNet50 reached 89.65%, so segmentation lowered accuracy for both ([notebooks/segmented](notebooks/segmented)).

A bagging and boosting ensemble on CNN features scored 98.18%, but on only 110 validation images. That number can't be compared with the table ([06_bagging_boosting](notebooks/06_bagging_boosting.ipynb)).

### Where the best model goes wrong

![VGG16 confusion matrix](results/vgg16_confusion_matrix.png)

VGG16 made 42 mistakes. In 26 of them it labelled early pre-B leukemia as benign, which is the most serious kind of error for a screening tool. ResNet50 shows the same pattern, with 30 such cases. Pre-B was recognised every time by both models.

## Data

[Acute Lymphoblastic Leukemia (ALL) image dataset](https://www.kaggle.com/datasets/mehradaria/leukemia) by Mehrad Aria et al.: 3,256 images from 89 patients, taken at Taleqani Hospital, Tehran. Each image also comes in a segmented version.

| Class | Images | Train | Test |
|---|---|---|---|
| Benign | 504 | 329 | 175 |
| Early pre-B | 985 | 600 | 385 |
| Pre-B | 963 | 600 | 363 |
| Pro-B | 804 | 500 | 304 |
| **Total** | **3,256** | **2,029** | **1,227** |

The images aren't included here. Download them from Kaggle and follow the steps below.

## Run it

```bash
pip install -r requirements.txt
python scripts/prepare_data.py path/to/unzipped/dataset   # recreates the exact splits in data/
jupyter notebook notebooks/
```

The notebooks keep the outputs of the original 2024 runs, which used Google Colab for the main models. Only the data paths have changed since, and they haven't been re-run from start to finish.

## Limitations

- **Validation images are also in the test set.** All 550 validation images are among the 1,227 test images. No training image is in the test set, and validation results weren't used to stop training or choose weights, but the validation curves are not an independent check.
- **Patients may appear in both training and test.** The split is by image, not by patient, so accuracy on new patients could be lower.
- **InceptionV3 and Xception were probably held back by their input.** Both expect pixels scaled to -1 to 1 and received 0 to 255. This is the first thing to fix before comparing architectures.
- **Forty training images are exact duplicates.**
- **Training sizes differ.** ResNet50 and InceptionV3 trained on all 2,029 training images. The other models used 80% of them.
- This is a student research project, not a diagnostic tool.

## Publication

This work is described in a book chapter that has been accepted and is not out yet: *Enhancing Leukemia Detection Through Advanced Image Processing and Convolutional Neural Network Architectures*. The chapter also covers particle swarm and cat swarm optimisation, with a best reported result of 96.41% (VGG16 with cat swarm). The code for those experiments isn't in this repository.

## Team

Built by Aditya Chede, Rishabh Joshi and Ahan Sridhar as a B.Tech project at Vellore Institute of Technology, supervised by Dr. Sridhar Raj S.

## Dataset citation

> Mehrad Aria, Mustafa Ghaderzadeh, Davood Bashash, Hassan Abolghasemi, Farkhondeh Asadi, and Azamossadat Hosseini, "Acute Lymphoblastic Leukemia (ALL) image dataset." Kaggle, 2021. DOI: 10.34740/KAGGLE/DSV/2175623.

> Ghaderzadeh M, Aria M, Hosseini A, Asadi F, Bashash D, Abolghasemi H. A fast and efficient CNN model for B-ALL diagnosis and its subtypes classification using peripheral blood smear images. Int J Intell Syst. 2022; 37: 5113-5133. doi:10.1002/int.22753

The dataset has its own licence on Kaggle.
