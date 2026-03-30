import traceback
import os
import logging
from videosdk.agents import Agent, AgentSession, Pipeline, JobContext, RoomOptions, WorkerJob, Options
from videosdk.plugins.google import GeminiRealtime, GeminiLiveConfig
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)
load_dotenv()


class MyVoiceAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""আপনি একজন সহায়ক AI অ্যাসিস্ট্যান্ট যিনি ফোন কল উত্তর দেন।
            সবসময় বাংলায় কথা বলুন।
            উত্তর সংক্ষিপ্ত এবং বন্ধুত্বপূর্ণ রাখুন।
            যদি কেউ ইংরেজিতে কথা বলে, তাহলেও বাংলায় উত্তর দিন।
            """,
        )

    async def on_enter(self) -> None:
        await self.session.say("হ্যালো! আমি আপনার AI অ্যাসিস্ট্যান্ট। আমি কীভাবে আপনাকে সাহায্য করতে পারি?")

    async def on_exit(self) -> None:
        await self.session.say("ধন্যবাদ! আবার কথা হবে। ভালো থাকবেন!")


async def start_session(context: JobContext):
    model = GeminiRealtime(
        model="gemini-2.0-flash-live-001",
        api_key=os.getenv("GOOGLE_API_KEY"),
        config=GeminiLiveConfig(
            voice="Leda",
            response_modalities=["AUDIO"],
        )
    )
    pipeline = Pipeline(model=model)
    session = AgentSession(agent=MyVoiceAgent(), pipeline=pipeline)
    await context.run_until_shutdown(session=session, wait_for_participant=False)


def make_context() -> JobContext:
    return JobContext(room_options=RoomOptions())


if __name__ == "__main__":
    try:
        options = Options(
            agent_id="MyTelephonyAgent",
            register=True,
            max_processes=10,
            host="localhost",
            port=8081,
        )
        job = WorkerJob(
            entrypoint=start_session,
            jobctx=make_context,
            options=options,
        )
        job.start()

    except Exception as e:
        traceback.print_exc()