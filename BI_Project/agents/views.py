from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from agents.agentDemo.graph import graph
from agents.prompts import SYSTEM_PROMPT

class AgentExecuteView(APIView):

    def post(self, request):
        fields = request.data.get("fields")
        reference_file = request.data.get("reference_file")

        if not fields or not reference_file:
            return Response(
                {"error": "fields and reference_file are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user_message = f"""
{SYSTEM_PROMPT}

Available fields:
{fields}

Reference transformer:
{reference_file}
"""

        result = graph.invoke({
            "user_input": user_message
        })

        if result.get("error"):
            return Response(
                {"error": result["error"]},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        return Response(result["structured_output"])
