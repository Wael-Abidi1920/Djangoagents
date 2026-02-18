from ETL.Extractor import Extractor
from ETL.Transformer import Transformer
from ETL.Loader import Loader
from typing import Dict, Any
from django.core.management import call_command


class Pipeline:
    """Orchestrate the complete ETL + Indexing process"""

    def __init__(self, json_file_path: str):
        self.json_file_path = json_file_path
        self.extractor = None
        self.raw_data = None
        self.transformer = None
        self.loader = None

        self.pipeline_data = {
            'extraction': None,
            'transformation': None,
            'loading': None,
            'indexing': None,  # 🔥 New stage
        }

    def run(self) -> Dict[str, Any]:
        """
        Execute the complete ETL + Haystack indexing pipeline
        """
        try:
            self.__extract()
            self.__transform()
            self.__load()
            self.__index()  # 🔥 Added indexing stage

            return self.get_pipeline_summary()

        except Exception as e:
            raise Exception(f"Pipeline execution failed: {str(e)}")

    # ==========================
    # 1️⃣ EXTRACT
    # ==========================
    def __extract(self) -> Dict[str, Any]:
        try:
            self.extractor = Extractor(self.json_file_path)
            self.raw_data = self.extractor.extract()

            self.pipeline_data['extraction'] = {
                'status': 'success',
                'records_extracted': len(self.raw_data),
            }

            return self.pipeline_data['extraction']

        except Exception as e:
            self.pipeline_data['extraction'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise

    # ==========================
    # 2️⃣ TRANSFORM
    # ==========================
    def __transform(self) -> Dict[str, Any]:
        try:
            if self.extractor is None:
                raise ValueError("Extraction not performed yet.")

            self.transformer = Transformer(self.raw_data)
            df = self.transformer.transform()

            stats = self.transformer.get_statistics()

            self.pipeline_data['transformation'] = {
                'status': 'success',
                'records_transformed': len(df),
                'statistics': stats,
            }

            return self.pipeline_data['transformation']

        except Exception as e:
            self.pipeline_data['transformation'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise

    # ==========================
    # 3️⃣ LOAD
    # ==========================
    def __load(self) -> Dict[str, Any]:
        try:
            if self.transformer is None:
                raise ValueError("Transformation not performed yet.")

            df = self.transformer.df
            self.loader = Loader(df)
            load_status = self.loader.load()

            self.pipeline_data['loading'] = {
                'status': 'success',
                'details': load_status,
            }

            return self.pipeline_data['loading']

        except Exception as e:
            self.pipeline_data['loading'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise

    # ==========================
    # 4️⃣ INDEX (HAYSTACK)
    # ==========================
    def __index(self) -> Dict[str, Any]:
        """
        Update Haystack search index after loading data
        """
        try:
            # Update search index
            call_command("update_index")

            self.pipeline_data['indexing'] = {
                'status': 'success',
                'message': 'Haystack index updated successfully'
            }

            return self.pipeline_data['indexing']

        except Exception as e:
            self.pipeline_data['indexing'] = {
                'status': 'failed',
                'error': str(e)
            }
            raise

    # ==========================
    # SUMMARY
    # ==========================
    def get_pipeline_summary(self) -> Dict[str, Any]:
        return {
            'pipeline_status': 'completed',
            'extraction': self.pipeline_data['extraction'],
            'transformation': self.pipeline_data['transformation'],
            'loading': self.pipeline_data['loading'],
            'indexing': self.pipeline_data['indexing'],
        }

