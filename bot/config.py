from dataclasses import dataclass
from environs import Env


@dataclass
class TgBot:
    token: str
    admins: list[int]

    @staticmethod
    def from_env(env: Env):
        token = env.str('BOT_TOKEN')
        admins = list(map(int, env.list('ADMINS')))

        return TgBot(token=token, admins=admins)


@dataclass
class Config:
    tg_bot: TgBot


def load_config(path: str | None = None):
    env = Env()

    env.read_env(path)

    return Config(
        tg_bot=TgBot.from_env(env)
    )