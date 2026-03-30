import json
import os
from backend.utils.logger import logger


class SymptomDataset:
    """
    Dataset handler for symptom-disease mapping
    """

    def __init__(self, data_path: str = "data/processed/symptoms.json"):
        self.data_path = data_path
        self.data = self._load_data()

    def _load_data(self):
        """
        Load dataset from file or fallback to default
        """
        try:
            if os.path.exists(self.data_path):
                with open(self.data_path, "r") as f:
                    logger.info("Loaded symptom dataset from file")
                    return json.load(f)

        except Exception as e:
            logger.error(f"Dataset load error: {str(e)}")

        # ✅ Fallback dataset
        logger.warning("Using default symptom dataset")

        return {
            "fever": ["Flu", "COVID-19"],
            "cough": ["Bronchitis", "Flu"],
            "headache": ["Migraine", "Stress"],
            "chest pain": ["Heart Disease", "Angina"],
            "vomiting": ["Food Poisoning", "Infection"]
        }

    def get_diseases(self, symptom: str):
        """
        Get diseases for a given symptom
        """
        symptom = symptom.lower().strip()
        return self.data.get(symptom, [])

    def search(self, query: str):
        """
        Search multiple symptoms in query
        """
        results = {}

        for symptom, diseases in self.data.items():
            if symptom in query.lower():
                results[symptom] = diseases

        return results


# ✅ Singleton instance
dataset = SymptomDataset()