<p align="center">
  <img src="assets/header.png" alt="header"><br>
</p>

<table align="center" style="border: none; border-collapse: collapse;">
  <tr>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/bernardolaurindo">
        <img src="assets/bernardo.png" alt="Bernardo Laurindo Gonzaga">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/henrique-da-r%C3%B3s/">
        <img src="assets/henrique.png" alt="Henrique de Lima Da Ros">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/leunam/">
        <img src="assets/leunam.png" alt="Leunam Sousa de Jesus">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://br.linkedin.com/in/lu%C3%ADsa-mangini">
        <img src="assets/luisa.png" alt="Luísa Mangini">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/marianalacerdareis/">
        <img src="assets/mariana.png" alt="Mariana Lacerda Reis">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/patrick-murachovsky-3572b3359">
        <img src="assets/patrick.png" alt="Patrick Natan Murachovsky">
      </a>
    </td>
    <td style="border: none; padding: 1;">
      <a href="https://www.linkedin.com/in/vitor-ribeiro-ms/">
        <img src="assets/vitor.png" alt="Vitor Ribeiro de Mattos Silva">
      </a>
    </td>
  </tr>
</table>

<p align="center">
  <img src="assets/bottom.png" alt="bottom">
</p>

## Faculty:

### Supervisor

- <a href="https://www.linkedin.com/in/juliastateri/">Julia Stateri</a>

### Instructors

- <a href="https://www.linkedin.com/in/bruna-mayer/">Bruna Mayer</a>
- <a href="https://www.linkedin.com/in/egondaxbacher/">Egon Daxbacher</a>
- <a href="https://www.linkedin.com/in/filipe-gon%C3%A7alves-08a55015b/">Filipe Gonçalves</a>
- <a href="https://www.linkedin.com/in/henrique-mohallem-paiva-6854b460/">Henrique Paiva</a>
- <a href="https://www.linkedin.com/in/thaisneubauer/">Thais Rodrigues Neubauer</a>

## 📝 Description

Fadel Transport and Logistics, a leading logistics company in Brazil and abroad, aims to optimize its operational costs with a special focus on fleet maintenance. Currently, the company faces the challenge of understanding the periodicity of parts replacement per operational unit and vehicle model. With a large and geographically distributed fleet, it is essential to identify wear patterns and anticipate the need for component replacements, especially for critical items such as tires and batteries.

The goal of this project is to develop a predictive model based on historical maintenance data, including information such as vehicle model, odometer readings, replaced parts, costs, and responsible branches. The model will be designed to answer strategic questions such as: “Which vehicles are more likely to require frequent replacement of specific parts?”, “What is the average replacement frequency per part type based on mileage and model?”, and “Can we predict when a part will need to be replaced again?”

With these insights, Fadel will be able to estimate future maintenance costs, identify outlier behaviors such as high replacement rates in low-mileage vehicles and classify the risk of premature component failure. The model will also help detect anomalies in part replacement costs by product, supplier, or branch.

The project is based on a single CSV database containing maintenance records since January 2023. It is important to note that no extensive data cleaning or restructuring is expected, and the model will be developed exclusively within the Google Colab environment. Time series approaches will not be used.

By the end of the project, Fadel expects to have a powerful analytical tool to support data-driven decisions, reduce operational losses, and enhance logistics efficiency.

<b>Link to demo video:</b> <a href="https://youtu.be/e3vS9m-xoa4?si=w7KtEkUHUCy9wFjT">Demo Video</a>

## 📁 Project Structure

Explanation of project root main folders and files:

- <b>readme.md</b>: this file serves as a general guide and explanation of the project (the one you're reading now).

- <b>assets</b>: contains all images and media used in the notebooks and documentation.

- <b>documents</b>: contains all project-related documents are stored here.

- <b>notebooks</b>: contains all Jupyter Notebooks created for project development.

## 💻 Running the Project

Here are the step-by-step instructions to run the project both locally using **Visual Studio Code** and in the cloud using **Google Colab**.  
Additionally, you’ll find instructions to launch the **Streamlit interface** for model visualization.

---

### _Prerequisites_

Before running the project, make sure you have the following:

- **Data File**: Ensure you have the `SERVICE_ORDER_BASE.xlsx` file.
- **Dependencies**: The required Python libraries are listed below — create a file named `requirements.txt` in the root folder and include the following:

```
pandas
numpy
scikit-learn
xgboost
scipy
matplotlib
seaborn
shap
lime
openpyxl
streamlit
joblib
```

---

### 1. Running Locally (with VS Code)

Follow these steps to set up and execute the project on your local machine.

1. **Clone the Repository**

   Open your terminal and clone this repository:

   ```bash
   git clone <YOUR_REPOSITORY_URL>
   cd 2025-2A-T16-IN03-G04
   ```

2. **Set Up the Data**

   Place the file `SERVICE_ORDER_BASE.xlsx` inside the `notebooks/data/` directory.  
   If the folder doesn’t exist, create it manually.

3. **Create a Virtual Environment**

   It’s recommended to use a virtual environment to manage project dependencies.

   ```bash
   # Create the virtual environment
   python3 -m venv .venv

   # Activate it (Linux/macOS)
   source .venv/bin/activate

   # Or activate it (Windows)
   .venv\Scripts\activate
   ```

4. **Install Dependencies**

   With the environment activated, install all necessary libraries:

   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Jupyter Notebooks**

   Open the project in **Visual Studio Code**, navigate to the `notebooks/` directory,  
   and open any `.ipynb` file (e.g., `final_model.ipynb`) to run the cells.

---

### 2. Running in Google Colab

You can also run the notebooks in **Google Colab** without installing anything locally.

1. **Open Google Colab**

   Visit [https://colab.research.google.com/](https://colab.research.google.com/).

2. **Upload the Notebook**

   Go to _File > Upload notebook..._ and select the `.ipynb` file from your local project (e.g., `final_model.ipynb`).

   > 💡 **Tip:** Save a copy to your Google Drive using _File > Save a copy in Drive_ to keep your progress.

3. **Upload the Data File**

   Since Colab can’t access your local files automatically:

   - Click the _folder icon_ on the left sidebar.
   - Create a folder named `data`.
   - Right-click it → _Upload_ → select your `SERVICE_ORDER_BASE.xlsx` file.

4. **Install Dependencies**

   Some packages may not be pre-installed. Run this command in a Colab cell:

   ```python
   !pip install xgboost shap lime openpyxl
   ```

5. **Run the Notebook**

   Run all cells using _Runtime > Run all_.

---

### 3. Running the Streamlit App (Interactive Interface)

If you want to visualize and interact with the model predictions using **Streamlit**, follow these steps:

1. **Install Streamlit**

   In your terminal, run:

   ```bash
   pip install streamlit
   ```

2. **Ensure Required Files Exist**

   Make sure the following files are located inside the `streamlit/` folder:

   - `feature_names.pkl`
   - `model_dejavu.pkl`

3. **Run the Streamlit App**

   In the terminal, navigate to the `streamlit` directory and start the application:

   ```bash
   cd ./streamlit/
   streamlit run front.py
   ```

4. **Access the App**

   Once the server starts, Streamlit will display a local URL (usually `http://localhost:8501/`).  
   Open it in your browser to explore the maintenance prediction dashboard.

## 🗃 Release History

- **1.0.0 - 10/11/2024**
  - `[Sprint 5]` Finalized the project with a complete ML pipeline, refined documentation, and selected the best-performing model (XGBoost).
- **0.8.0 - 09/27/2024**
  - `[Sprint 4]` Implemented and compared four different regression models (Linear Regression, KNN, Random Forest, XGBoost), including hyperparameter tuning with GridSearchCV and cross-validation.
- **0.6.0 - 09/13/2024**
  - `[Sprint 3]` Developed the data preprocessing pipeline, engineered new features, and built the first baseline predictive model, evaluating it with MAE, RMSE, and R².
- **0.4.0 - 08/30/2024**
  - `[Sprint 2]` Conducted exploratory data analysis (EDA), defined the problem as a regression task (predicting days to next maintenance), and selected initial features and evaluation metrics.
- **0.2.0 - 08/16/2024**
  - `[Sprint 1]` Completed the business understanding phase, defining the project's scope and understanding Fadel's core problem and objectives.

## 📋 License

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.dev/Intelihub/Template_M3">GIT MODEL INTELI</a> PerPeTuo by Inteli, [Bernardo Laurindo Gonzaga](https://www.linkedin.com/in/bernardolaurindo/), [Henrique de Lima Da Ros](https://www.linkedin.com/in/henrique-da-r%C3%B3s/), [Leunam sousa de jesus](https://www.linkedin.com/in/leunam/), [Luísa Mandini](https://br.linkedin.com/in/lu%C3%ADsa-mangini), [Mariana Lacerda Reis](https://www.linkedin.com/in/marianalacerdareis/), [Patrick Natan Murachovsky](https://www.linkedin.com/in/patrick-murachovsky-3572b3359?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app), [Ribeiro de Mattos silva](https://www.linkedin.com/in/vitor-ribeiro-ms/) is licensed under <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>
