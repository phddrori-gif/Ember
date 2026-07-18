from ember.ai.runtime import AIRuntime
from ember.ai.types import AIRequest, AIResponse



class FakeProvider:


    def generate(
        self,
        request: AIRequest
    ) -> AIResponse:

        return AIResponse(
            text=(
                "Echo: "
                + request.prompt
            ),
            model="fake"
        )



def test_ai_runtime():

    ai = AIRuntime(
        FakeProvider()
    )


    response = ai.chat(
        "hello Ember"
    )


    assert response == (
        "Echo: hello Ember"
    )
