# ICMS Classification API

A machine learning API for automatically classifying construction cost descriptions into the International Construction Measurement Standard (ICMS) codes.

## Overview

This API provides automated classification of natural language descriptions from Bills of Quantities (BoQs) into ICMS codes. The model was trained on over 50,000 item descriptions from 24 large UK infrastructure construction projects, achieving over 90% F1 score across 32 ICMS categories.

This research was conducted as part of the TIES Living Lab programme, specifically within Work Package 2: AI for Data Mining. TIES Living Lab is a transformative collaboration of 25 partners working with Government, i3P and the Construction Innovation Hub to deliver innovation in transport infrastructure through the use of data, technology and Modern Methods of Construction.

**Demo:** [www.icms-classifier.com](https://www.icms-classifier.com)

## Citation

If you use this API or find this work useful, please cite:
```
@article{deza2022machine,
  title={A Machine Learning Approach to Classifying Construction Cost Documents into the International Construction Measurement Standard},
  author={Deza, J. Ignacio and Ihshaish, Hisham and Mahdjoubi, Lamine},
  journal={arXiv preprint arXiv:2211.07705},
  year={2022}
}
```

Paper: [arXiv:2211.07705](https://arxiv.org/abs/2211.07705)

## Features

- **Classification**: Predict ICMS codes from construction item descriptions
- **Code lookup**: Retrieve ICMS descriptions from codes
- **Batch processing**: Process up to 1000 items per request
- **REST API**: Simple JSON-based API

## API Endpoints

### Health Check
```
GET /
```

**Response:**
```json
{
  "success": "true",
  "response": "API working correctly"
}
```

### Classify Items
```
POST /icms/
```

**Request:**
```json
{
  "name": ["Excavation and earthworks", "Site scaffolding installation"]
}
```

**Response:**
```json
{
  "classification": [
    {
      "success": "true",
      "Message": "Excavation and earthworks",
      "ICMS": "1.02.010",
      "Description": "Capital Construction Costs \\ Substructure \\ Embankments/cuttings",
      "R2": "1",
      "R3": "02",
      "R4": "010",
      "Desc2": "Capital Construction Costs",
      "Desc3": "Substructure",
      "Desc4": "Embankments/cuttings"
    },
    {
      "success": "true",
      "Message": "Site scaffolding installation",
      "ICMS": "1.08.050",
      "Description": "Capital Construction Costs \\Preliminaries | Constructor's site overheads | general requirements\\ Commonly shared scaffolding",
      "R2": "1",
      "R3": "08",
      "R4": "050",
      "Desc2": "Capital Construction Costs",
      "Desc3": "Preliminaries | Constructor's site overheads | general requirements",
      "Desc4": "Commonly shared scaffolding"
    }
  ]
}
```

### Get Description from Code
```
GET /desc/<code>
```

**Example:**
```
GET /desc/1.05.050
```

**Response:**
```json
{
  "success": "true",
  "ICMS": "1.05.050",
  "Description": "Capital Construction Costs \\ Services and equipment \\ High-voltage power supply",
  "R2": "1",
  "R3": "05",
  "R4": "050",
  "Desc2": "Capital Construction Costs",
  "Desc3": "Services and equipment",
  "Desc4": "High-voltage power supply"
}
```

### Batch Code Lookup
```
POST /desc/
```

**Request:**
```json
{
  "code": ["1.01.010", "1.08.020"]
}
```

**Response:**
```json
{
  "descriptions": [
    {
      "success": "true",
      "ICMS": "1.01.010",
      "Description": "Capital Construction Costs \\ Demolition, site preparation and formation \\ Site survey and investigation",
      "R2": "1",
      "R3": "01",
      "R4": "010",
      "Desc2": "Capital Construction Costs",
      "Desc3": "Demolition, site preparation and formation",
      "Desc4": "Site survey and investigation"
    },
    {
      "success": "true",
      "ICMS": "1.08.020",
      "Description": "Capital Construction Costs \\Preliminaries | Constructor's site overheads | general requirements\\ Temporary access roads and storage areas, traffic management and diversion (at the Constructors' discretion)",
      "R2": "1",
      "R3": "08",
      "R4": "020",
      "Desc2": "Capital Construction Costs",
      "Desc3": "Preliminaries | Constructor's site overheads | general requirements",
      "Desc4": "Temporary access roads and storage areas, traffic management and diversion (at the Constructors' discretion)"
    }
  ]
}
```

## Model Details

- **Algorithm**: Random Forest Classifier
- **Features**: TF-IDF vectorisation with custom vocabulary
- **Training data**: 50,000+ BoQ descriptions from 24 UK infrastructure projects
- **Performance**: >90% F1 score on 32 ICMS categories

The model uses a simple but effective approach based on the finding that BoQ text is short, descriptive, and technical, with information embedded in local key features rather than long-range dependencies.

## Technical Stack

- Python 3.9
- scikit-learn 1.0.2
- Flask 2.0.2
- NLTK 3.6.5

## About TIES Living Lab

The TIES (Transport Infrastructure Efficiency Strategy) Living Lab is a groundbreaking collaboration of 25 industry partners working alongside Government bodies, i3P, and the Construction Innovation Hub. The programme leverages data, technology, and Modern Methods of Construction (MMC) within live transport infrastructure projects to deliver transformative value across the UK transport infrastructure sector.

Funded through an Innovate UK grant via the Transforming Construction programme, with additional contributions from the Department for Transport, HS2, Transport for London, Network Rail, and Highways England, the Living Lab comprises 11 working projects organised into three key areas:

- **Data Research Projects** - Including metrics, benchmarking, AI for data mining, and identifying drivers of project performance
- **Demonstrator Projects** - Showcasing MMC applications across Network Rail and Transport for London infrastructure
- **Digital Tools** - Developing innovative solutions for intelligent infrastructure construction

The programme's strategic outcomes focus on improving project setup, achieving better value assurance through benchmarking, accelerating MMC adoption, and establishing a catalyst for long-term cultural change across the construction sector.

This ICMS classification tool was developed as part of **Work Package 2: AI for Data Mining**, utilising real project data contributed by the Living Lab partners to advance automated cost classification in construction.

More information: [https://tieslivinglab.co.uk/](https://tieslivinglab.co.uk/)

## Limitations

- Trained on UK transport infrastructure project data
- Best performance on construction-related descriptions

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

**J. Ignacio Deza**

For questions or collaboration enquiries, please open an issue on GitHub.

## Acknowledgements

This research was funded by the TIES Living Lab Innovate UK project. The training data was generously contributed by the Living Lab partners, including major UK transport infrastructure organisations. Special thanks to all partners who participated in the data collection and validation process across 24 large-scale infrastructure projects.
