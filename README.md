# Web Data Pipeline

![Automation Demo](images/automacao.gif)

## Overview

Web Data Pipeline is a Python-based automation project designed to collect, process, and organize structured data from web sources.

The application uses browser automation to search information across multiple platforms, applies validation rules, handles pagination, and exports the processed results into an Excel file.

The project was developed with a focus on automation reliability, reusable components, and data processing workflows.

---

## Problem

Many business processes still require repetitive manual searches across different websites, copying information, validating results, and updating spreadsheets.

This project demonstrates how these repetitive tasks can be automated through:

- Web browser automation
- Data extraction
- Multiple source integration
- Data validation
- Structured output generation

---

# Solution Architecture

![Architecture](images/arquitetura.png)

The application follows a modular structure:

web-data-pipeline/

├── main.py
│
├── scrappers/
│ ├── gutenberg.py
│ └── bookstocrape.py
│
├── services/
│ └── utils.py
│
├── images/
│
├── Produtos.xlsx
├── ProdutosAtualizados.xlsx
└── requirements.txt


---

# Automation Workflow

![Workflow](images/fluxograma.png)

The pipeline follows this process:

1. Load input data from Excel
2. Search information from the primary source
3. Validate returned results
4. Use a fallback source when necessary
5. Extract and normalize data
6. Export the final dataset

---

# Input Data

The automation starts with a structured Excel file containing the information to be processed.

![Input Data](images/produtos.png)

---

# Data Collection Strategy

The project uses a multi-source approach.

The first source is queried and, if no valid result is found, the automation automatically switches to the secondary source.

This improves reliability and prevents the workflow from stopping due to missing data.

## Search Validation Logic

![Gutenberg Logic](images/logica_gutenberg.png)

The validation process checks:

- Title matching
- Author matching
- Result availability
- Data extraction conditions

---

# Pagination Handling

Some sources require navigating through multiple pages.

The automation handles pagination by identifying and interacting with the next-page button.

![Pagination](images/botao_next.png)

---

# Implementation

The main application controls the complete workflow:

![Main Script](images/main.png)

The code is organized using separate responsibilities:

- Scrapers handle website interactions
- Services handle reusable utilities
- Main controls the execution flow

---

# Execution Example

The automation runs through the browser and processes each item automatically.

![Execution](images/automation_execution.png)

The terminal output provides execution feedback and extracted information.

![Terminal Output](images/execution_terminal.png)

---

# Final Result

After processing all records, the pipeline generates an updated Excel file containing the collected information.

![Updated Data](images/produtos_atualizados.png)

---

# Technologies

- Python
- Playwright
- Pandas
- OpenPyXL
- Web Scraping
- Browser Automation
- Data Processing

---

# Key Features

✅ Automated web data collection  
✅ Multi-source search strategy  
✅ Fallback mechanism  
✅ Pagination support  
✅ Data validation  
✅ Excel report generation  
✅ Modular project structure  

---

# Future Improvements

Possible improvements:

- Add automated tests with Pytest
- Add logging system
- Add configuration files
- Add database storage
- Create API integration layer
- Add scheduling support

---

## Author

Matheus Giuliano

Python Developer | Automation & Data
