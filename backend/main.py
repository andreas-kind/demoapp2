from litestar import Litestar, get
from litestar.config.cors import CORSConfig
from litestar.openapi import OpenAPIConfig
from .api_controller import api_controller

app = Litestar(
    [api_controller],
    openapi_config=OpenAPIConfig(
        title="Contact API",
        version="1.0.0",
        description="API for managing contacts",
        path="/swagger",
    ),
    cors_config=CORSConfig(
        allow_origins=["http://localhost:5173","*"],
        allow_methods=["GET"],
        allow_headers=["*"],
    )
)