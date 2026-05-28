from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_player_mission_progress(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerMissionProgress)

    player_mission_progress_all = query.all()
    player_mission_progress_all = (
        [new_data.to_dict() for new_data in player_mission_progress_all]
        if player_mission_progress_all
        else player_mission_progress_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_mission_progress_all": player_mission_progress_all},
    }
    return res


async def get_player_achievements(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerAchievements)

    player_achievements_all = query.all()
    player_achievements_all = (
        [new_data.to_dict() for new_data in player_achievements_all]
        if player_achievements_all
        else player_achievements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_achievements_all": player_achievements_all},
    }
    return res


async def get_leaderboard_entries(
    request: Request,
    db: Session,
):

    query = db.query(models.LeaderboardEntries)

    leaderboard_entries_all = query.all()
    leaderboard_entries_all = (
        [new_data.to_dict() for new_data in leaderboard_entries_all]
        if leaderboard_entries_all
        else leaderboard_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_all": leaderboard_entries_all},
    }
    return res


async def get_player_season_rewards(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerSeasonRewards)

    player_season_rewards_all = query.all()
    player_season_rewards_all = (
        [new_data.to_dict() for new_data in player_season_rewards_all]
        if player_season_rewards_all
        else player_season_rewards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_season_rewards_all": player_season_rewards_all},
    }
    return res


async def get_maps(
    request: Request,
    db: Session,
):

    query = db.query(models.Maps)

    maps_all = query.all()
    maps_all = [new_data.to_dict() for new_data in maps_all] if maps_all else maps_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maps_all": maps_all},
    }
    return res


async def get_leaderboard(
    request: Request,
    db: Session,
):

    query = db.query(models.Leaderboard)

    leaderboard_all = query.all()
    leaderboard_all = (
        [new_data.to_dict() for new_data in leaderboard_all]
        if leaderboard_all
        else leaderboard_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_all": leaderboard_all},
    }
    return res


async def get_multiplayer_lobbies(
    request: Request,
    db: Session,
):

    query = db.query(models.MultiplayerLobbies)

    multiplayer_lobbies_all = query.all()
    multiplayer_lobbies_all = (
        [new_data.to_dict() for new_data in multiplayer_lobbies_all]
        if multiplayer_lobbies_all
        else multiplayer_lobbies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"multiplayer_lobbies_all": multiplayer_lobbies_all},
    }
    return res


async def get_police_chase_records(
    request: Request,
    db: Session,
):

    query = db.query(models.PoliceChaseRecords)

    police_chase_records_all = query.all()
    police_chase_records_all = (
        [new_data.to_dict() for new_data in police_chase_records_all]
        if police_chase_records_all
        else police_chase_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"police_chase_records_all": police_chase_records_all},
    }
    return res


async def get_drift_challenge_scores(
    request: Request,
    db: Session,
):

    query = db.query(models.DriftChallengeScores)

    drift_challenge_scores_all = query.all()
    drift_challenge_scores_all = (
        [new_data.to_dict() for new_data in drift_challenge_scores_all]
        if drift_challenge_scores_all
        else drift_challenge_scores_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_challenge_scores_all": drift_challenge_scores_all},
    }
    return res


async def get_lobby_participants(
    request: Request,
    db: Session,
):

    query = db.query(models.LobbyParticipants)

    lobby_participants_all = query.all()
    lobby_participants_all = (
        [new_data.to_dict() for new_data in lobby_participants_all]
        if lobby_participants_all
        else lobby_participants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lobby_participants_all": lobby_participants_all},
    }
    return res


async def get_player_inventory(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerInventory)

    player_inventory_all = query.all()
    player_inventory_all = (
        [new_data.to_dict() for new_data in player_inventory_all]
        if player_inventory_all
        else player_inventory_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_inventory_all": player_inventory_all},
    }
    return res


async def get_cosmetic_items(
    request: Request,
    db: Session,
):

    query = db.query(models.CosmeticItems)

    cosmetic_items_all = query.all()
    cosmetic_items_all = (
        [new_data.to_dict() for new_data in cosmetic_items_all]
        if cosmetic_items_all
        else cosmetic_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cosmetic_items_all": cosmetic_items_all},
    }
    return res


async def get_car_customizations(
    request: Request,
    db: Session,
):

    query = db.query(models.CarCustomizations)

    car_customizations_all = query.all()
    car_customizations_all = (
        [new_data.to_dict() for new_data in car_customizations_all]
        if car_customizations_all
        else car_customizations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_customizations_all": car_customizations_all},
    }
    return res


async def get_race_sessions(
    request: Request,
    db: Session,
):

    query = db.query(models.RaceSessions)

    race_sessions_all = query.all()
    race_sessions_all = (
        [new_data.to_dict() for new_data in race_sessions_all]
        if race_sessions_all
        else race_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_sessions_all": race_sessions_all},
    }
    return res


async def get_rank_season_rewards(
    request: Request,
    db: Session,
):

    query = db.query(models.RankSeasonRewards)

    rank_season_rewards_all = query.all()
    rank_season_rewards_all = (
        [new_data.to_dict() for new_data in rank_season_rewards_all]
        if rank_season_rewards_all
        else rank_season_rewards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_season_rewards_all": rank_season_rewards_all},
    }
    return res


async def get_repair_shops(
    request: Request,
    db: Session,
):

    query = db.query(models.RepairShops)

    repair_shops_all = query.all()
    repair_shops_all = (
        [new_data.to_dict() for new_data in repair_shops_all]
        if repair_shops_all
        else repair_shops_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_shops_all": repair_shops_all},
    }
    return res


async def get_story_missions(
    request: Request,
    db: Session,
):

    query = db.query(models.StoryMissions)

    story_missions_all = query.all()
    story_missions_all = (
        [new_data.to_dict() for new_data in story_missions_all]
        if story_missions_all
        else story_missions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_missions_all": story_missions_all},
    }
    return res


async def get_car_catalog(
    request: Request,
    db: Session,
):

    query = db.query(models.CarCatalog)

    car_catalog_all = query.all()
    car_catalog_all = (
        [new_data.to_dict() for new_data in car_catalog_all]
        if car_catalog_all
        else car_catalog_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_catalog_all": car_catalog_all},
    }
    return res


async def get_fuel_transactions(
    request: Request,
    db: Session,
):

    query = db.query(models.FuelTransactions)

    fuel_transactions_all = query.all()
    fuel_transactions_all = (
        [new_data.to_dict() for new_data in fuel_transactions_all]
        if fuel_transactions_all
        else fuel_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fuel_transactions_all": fuel_transactions_all},
    }
    return res


async def get_characters(
    request: Request,
    db: Session,
):

    query = db.query(models.Characters)

    characters_all = query.all()
    characters_all = (
        [new_data.to_dict() for new_data in characters_all]
        if characters_all
        else characters_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_all": characters_all},
    }
    return res


async def get_player_characters(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerCharacters)

    player_characters_all = query.all()
    player_characters_all = (
        [new_data.to_dict() for new_data in player_characters_all]
        if player_characters_all
        else player_characters_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_characters_all": player_characters_all},
    }
    return res


async def get_player_friends(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerFriends)

    player_friends_all = query.all()
    player_friends_all = (
        [new_data.to_dict() for new_data in player_friends_all]
        if player_friends_all
        else player_friends_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_friends_all": player_friends_all},
    }
    return res


async def post_cars(
    request: Request,
    db: Session,
    raw_data: schemas.PostCars,
):
    user_id: Union[int, float] = raw_data.user_id
    model_name: str = raw_data.model_name
    brand_inspiration: str = raw_data.brand_inspiration
    performance_tier: Union[int, float] = raw_data.performance_tier
    paint_color: str = raw_data.paint_color
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "model_name": model_name,
        "paint_color": paint_color,
        "created_at_dt": created_at_dt,
        "performance_tier": performance_tier,
        "brand_inspiration": brand_inspiration,
    }
    new_cars = models.Cars(**record_to_be_added)
    db.add(new_cars)
    db.commit()
    db.refresh(new_cars)
    cars_inserted_record = new_cars.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cars_inserted_record": cars_inserted_record},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_race_modes(
    request: Request,
    db: Session,
):

    query = db.query(models.RaceModes)

    race_modes_all = query.all()
    race_modes_all = (
        [new_data.to_dict() for new_data in race_modes_all]
        if race_modes_all
        else race_modes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_modes_all": race_modes_all},
    }
    return res


async def get_player_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.PlayerProfiles)

    player_profiles_all = query.all()
    player_profiles_all = (
        [new_data.to_dict() for new_data in player_profiles_all]
        if player_profiles_all
        else player_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_profiles_all": player_profiles_all},
    }
    return res


async def get_cars(
    request: Request,
    db: Session,
):

    query = db.query(models.Cars)

    cars_all = query.all()
    cars_all = [new_data.to_dict() for new_data in cars_all] if cars_all else cars_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cars_all": cars_all},
    }
    return res


async def get_car_catalog_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CarCatalog)
    query = query.filter(and_(models.CarCatalog.id == id))

    car_catalog_one = query.first()

    car_catalog_one = (
        (
            car_catalog_one.to_dict()
            if hasattr(car_catalog_one, "to_dict")
            else vars(car_catalog_one)
        )
        if car_catalog_one
        else car_catalog_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_catalog_one": car_catalog_one},
    }
    return res


async def post_car_catalog(
    request: Request,
    db: Session,
    raw_data: schemas.PostCarCatalog,
):
    model_name: str = raw_data.model_name
    brand_inspiration: str = raw_data.brand_inspiration
    base_speed: Union[int, float] = raw_data.base_speed
    base_handling: Union[int, float] = raw_data.base_handling
    base_drift_rating: Union[int, float] = raw_data.base_drift_rating
    nitro_capacity: Union[int, float] = raw_data.nitro_capacity
    engine_sound_profile: str = raw_data.engine_sound_profile
    unlock_cost: Union[int, float] = raw_data.unlock_cost
    is_unlocked_by_default: Union[int, float] = raw_data.is_unlocked_by_default
    rarity_tier: str = raw_data.rarity_tier
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "base_speed": base_speed,
        "model_name": model_name,
        "rarity_tier": rarity_tier,
        "unlock_cost": unlock_cost,
        "base_handling": base_handling,
        "created_at_dt": created_at_dt,
        "nitro_capacity": nitro_capacity,
        "base_drift_rating": base_drift_rating,
        "brand_inspiration": brand_inspiration,
        "engine_sound_profile": engine_sound_profile,
        "is_unlocked_by_default": is_unlocked_by_default,
    }
    new_car_catalog = models.CarCatalog(**record_to_be_added)
    db.add(new_car_catalog)
    db.commit()
    db.refresh(new_car_catalog)
    car_catalog_inserted_record = new_car_catalog.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_catalog_inserted_record": car_catalog_inserted_record},
    }
    return res


async def put_car_catalog_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCarCatalogId,
):
    id: str = raw_data.id
    model_name: str = raw_data.model_name
    brand_inspiration: str = raw_data.brand_inspiration
    base_speed: Union[int, float] = raw_data.base_speed
    base_handling: Union[int, float] = raw_data.base_handling
    base_drift_rating: Union[int, float] = raw_data.base_drift_rating
    nitro_capacity: Union[int, float] = raw_data.nitro_capacity
    engine_sound_profile: str = raw_data.engine_sound_profile
    unlock_cost: Union[int, float] = raw_data.unlock_cost
    is_unlocked_by_default: Union[int, float] = raw_data.is_unlocked_by_default
    rarity_tier: str = raw_data.rarity_tier
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CarCatalog)
    query = query.filter(and_(models.CarCatalog.id == id))
    car_catalog_edited_record = query.first()

    if car_catalog_edited_record:
        for key, value in {
            "id": id,
            "base_speed": base_speed,
            "model_name": model_name,
            "rarity_tier": rarity_tier,
            "unlock_cost": unlock_cost,
            "base_handling": base_handling,
            "created_at_dt": created_at_dt,
            "nitro_capacity": nitro_capacity,
            "base_drift_rating": base_drift_rating,
            "brand_inspiration": brand_inspiration,
            "engine_sound_profile": engine_sound_profile,
            "is_unlocked_by_default": is_unlocked_by_default,
        }.items():
            setattr(car_catalog_edited_record, key, value)

        db.commit()

        db.refresh(car_catalog_edited_record)

        car_catalog_edited_record = (
            car_catalog_edited_record.to_dict()
            if hasattr(car_catalog_edited_record, "to_dict")
            else vars(car_catalog_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_catalog_edited_record": car_catalog_edited_record},
    }
    return res


async def delete_car_catalog_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CarCatalog)
    query = query.filter(and_(models.CarCatalog.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        car_catalog_deleted = record_to_delete.to_dict()
    else:
        car_catalog_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_catalog_deleted": car_catalog_deleted},
    }
    return res


async def get_characters_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Characters)
    query = query.filter(and_(models.Characters.id == id))

    characters_one = query.first()

    characters_one = (
        (
            characters_one.to_dict()
            if hasattr(characters_one, "to_dict")
            else vars(characters_one)
        )
        if characters_one
        else characters_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_one": characters_one},
    }
    return res


async def post_characters(
    request: Request,
    db: Session,
    raw_data: schemas.PostCharacters,
):
    name: str = raw_data.name
    lore_description: str = raw_data.lore_description
    passive_ability: str = raw_data.passive_ability
    passive_ability_value: float = raw_data.passive_ability_value
    visual_aura_color: str = raw_data.visual_aura_color
    badge_icon_url: str = raw_data.badge_icon_url
    unlock_condition: str = raw_data.unlock_condition
    rarity_tier: str = raw_data.rarity_tier
    hud_accent_color: str = raw_data.hud_accent_color
    aura_color: str = raw_data.aura_color
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "aura_color": aura_color,
        "rarity_tier": rarity_tier,
        "created_at_dt": created_at_dt,
        "badge_icon_url": badge_icon_url,
        "passive_ability": passive_ability,
        "hud_accent_color": hud_accent_color,
        "lore_description": lore_description,
        "unlock_condition": unlock_condition,
        "visual_aura_color": visual_aura_color,
        "passive_ability_value": passive_ability_value,
    }
    new_characters = models.Characters(**record_to_be_added)
    db.add(new_characters)
    db.commit()
    db.refresh(new_characters)
    characters_inserted_record = new_characters.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_inserted_record": characters_inserted_record},
    }
    return res


async def put_characters_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCharactersId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    lore_description: str = raw_data.lore_description
    passive_ability: str = raw_data.passive_ability
    passive_ability_value: float = raw_data.passive_ability_value
    visual_aura_color: str = raw_data.visual_aura_color
    badge_icon_url: str = raw_data.badge_icon_url
    unlock_condition: str = raw_data.unlock_condition
    rarity_tier: str = raw_data.rarity_tier
    hud_accent_color: str = raw_data.hud_accent_color
    aura_color: str = raw_data.aura_color
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Characters)
    query = query.filter(and_(models.Characters.id == id))
    characters_edited_record = query.first()

    if characters_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "aura_color": aura_color,
            "rarity_tier": rarity_tier,
            "created_at_dt": created_at_dt,
            "badge_icon_url": badge_icon_url,
            "passive_ability": passive_ability,
            "hud_accent_color": hud_accent_color,
            "lore_description": lore_description,
            "unlock_condition": unlock_condition,
            "visual_aura_color": visual_aura_color,
            "passive_ability_value": passive_ability_value,
        }.items():
            setattr(characters_edited_record, key, value)

        db.commit()

        db.refresh(characters_edited_record)

        characters_edited_record = (
            characters_edited_record.to_dict()
            if hasattr(characters_edited_record, "to_dict")
            else vars(characters_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_edited_record": characters_edited_record},
    }
    return res


async def delete_characters_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Characters)
    query = query.filter(and_(models.Characters.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        characters_deleted = record_to_delete.to_dict()
    else:
        characters_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"characters_deleted": characters_deleted},
    }
    return res


async def get_fuel_transactions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FuelTransactions)
    query = query.filter(and_(models.FuelTransactions.id == id))

    fuel_transactions_one = query.first()

    fuel_transactions_one = (
        (
            fuel_transactions_one.to_dict()
            if hasattr(fuel_transactions_one, "to_dict")
            else vars(fuel_transactions_one)
        )
        if fuel_transactions_one
        else fuel_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fuel_transactions_one": fuel_transactions_one},
    }
    return res


async def post_fuel_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostFuelTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    car_id: Union[int, float] = raw_data.car_id
    transaction_type: str = raw_data.transaction_type
    fuel_amount: float = raw_data.fuel_amount
    repair_shop_id: Union[int, float] = raw_data.repair_shop_id
    currency_spent: Union[int, float] = raw_data.currency_spent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "car_id": car_id,
        "user_id": user_id,
        "fuel_amount": fuel_amount,
        "created_at_dt": created_at_dt,
        "currency_spent": currency_spent,
        "repair_shop_id": repair_shop_id,
        "transaction_type": transaction_type,
    }
    new_fuel_transactions = models.FuelTransactions(**record_to_be_added)
    db.add(new_fuel_transactions)
    db.commit()
    db.refresh(new_fuel_transactions)
    fuel_transactions_inserted_record = new_fuel_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "fuel_transactions_inserted_record": fuel_transactions_inserted_record
        },
    }
    return res


async def put_fuel_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFuelTransactionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    car_id: Union[int, float] = raw_data.car_id
    transaction_type: str = raw_data.transaction_type
    fuel_amount: float = raw_data.fuel_amount
    repair_shop_id: Union[int, float] = raw_data.repair_shop_id
    currency_spent: Union[int, float] = raw_data.currency_spent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FuelTransactions)
    query = query.filter(and_(models.FuelTransactions.id == id))
    fuel_transactions_edited_record = query.first()

    if fuel_transactions_edited_record:
        for key, value in {
            "id": id,
            "car_id": car_id,
            "user_id": user_id,
            "fuel_amount": fuel_amount,
            "created_at_dt": created_at_dt,
            "currency_spent": currency_spent,
            "repair_shop_id": repair_shop_id,
            "transaction_type": transaction_type,
        }.items():
            setattr(fuel_transactions_edited_record, key, value)

        db.commit()

        db.refresh(fuel_transactions_edited_record)

        fuel_transactions_edited_record = (
            fuel_transactions_edited_record.to_dict()
            if hasattr(fuel_transactions_edited_record, "to_dict")
            else vars(fuel_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fuel_transactions_edited_record": fuel_transactions_edited_record},
    }
    return res


async def delete_fuel_transactions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FuelTransactions)
    query = query.filter(and_(models.FuelTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fuel_transactions_deleted = record_to_delete.to_dict()
    else:
        fuel_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fuel_transactions_deleted": fuel_transactions_deleted},
    }
    return res


async def get_player_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerProfiles)
    query = query.filter(and_(models.PlayerProfiles.id == id))

    player_profiles_one = query.first()

    player_profiles_one = (
        (
            player_profiles_one.to_dict()
            if hasattr(player_profiles_one, "to_dict")
            else vars(player_profiles_one)
        )
        if player_profiles_one
        else player_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_profiles_one": player_profiles_one},
    }
    return res


async def post_player_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    username: str = raw_data.username
    rank_tier: str = raw_data.rank_tier
    rank_points: Union[int, float] = raw_data.rank_points
    total_xp: Union[int, float] = raw_data.total_xp
    currency_balance: Union[int, float] = raw_data.currency_balance
    selected_character_id: Union[int, float] = raw_data.selected_character_id
    selected_car_id: Union[int, float] = raw_data.selected_car_id
    is_guest: Union[int, float] = raw_data.is_guest
    total_wins: Union[int, float] = raw_data.total_wins
    total_races: Union[int, float] = raw_data.total_races
    police_escape_streak: Union[int, float] = raw_data.police_escape_streak
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "is_guest": is_guest,
        "total_xp": total_xp,
        "username": username,
        "rank_tier": rank_tier,
        "total_wins": total_wins,
        "rank_points": rank_points,
        "total_races": total_races,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "selected_car_id": selected_car_id,
        "currency_balance": currency_balance,
        "police_escape_streak": police_escape_streak,
        "selected_character_id": selected_character_id,
    }
    new_player_profiles = models.PlayerProfiles(**record_to_be_added)
    db.add(new_player_profiles)
    db.commit()
    db.refresh(new_player_profiles)
    player_profiles_inserted_record = new_player_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_profiles_inserted_record": player_profiles_inserted_record},
    }
    return res


async def put_player_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    username: str = raw_data.username
    rank_tier: str = raw_data.rank_tier
    rank_points: Union[int, float] = raw_data.rank_points
    total_xp: Union[int, float] = raw_data.total_xp
    currency_balance: Union[int, float] = raw_data.currency_balance
    selected_character_id: Union[int, float] = raw_data.selected_character_id
    selected_car_id: Union[int, float] = raw_data.selected_car_id
    is_guest: Union[int, float] = raw_data.is_guest
    total_wins: Union[int, float] = raw_data.total_wins
    total_races: Union[int, float] = raw_data.total_races
    police_escape_streak: Union[int, float] = raw_data.police_escape_streak
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PlayerProfiles)
    query = query.filter(and_(models.PlayerProfiles.id == id))
    player_profiles_edited_record = query.first()

    if player_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_guest": is_guest,
            "total_xp": total_xp,
            "username": username,
            "rank_tier": rank_tier,
            "total_wins": total_wins,
            "rank_points": rank_points,
            "total_races": total_races,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "selected_car_id": selected_car_id,
            "currency_balance": currency_balance,
            "police_escape_streak": police_escape_streak,
            "selected_character_id": selected_character_id,
        }.items():
            setattr(player_profiles_edited_record, key, value)

        db.commit()

        db.refresh(player_profiles_edited_record)

        player_profiles_edited_record = (
            player_profiles_edited_record.to_dict()
            if hasattr(player_profiles_edited_record, "to_dict")
            else vars(player_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_profiles_edited_record": player_profiles_edited_record},
    }
    return res


async def get_cars_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Cars)
    query = query.filter(and_(models.Cars.id == id))

    cars_one = query.first()

    cars_one = (
        (cars_one.to_dict() if hasattr(cars_one, "to_dict") else vars(cars_one))
        if cars_one
        else cars_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cars_one": cars_one},
    }
    return res


async def get_player_characters_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerCharacters)
    query = query.filter(and_(models.PlayerCharacters.id == id))

    player_characters_one = query.first()

    player_characters_one = (
        (
            player_characters_one.to_dict()
            if hasattr(player_characters_one, "to_dict")
            else vars(player_characters_one)
        )
        if player_characters_one
        else player_characters_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_characters_one": player_characters_one},
    }
    return res


async def post_player_characters(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerCharacters,
):
    user_id: Union[int, float] = raw_data.user_id
    character_id: Union[int, float] = raw_data.character_id
    unlocked_at_dt: str = convert_to_datetime(raw_data.unlocked_at_dt)
    is_active: Union[int, float] = raw_data.is_active

    record_to_be_added = {
        "user_id": user_id,
        "is_active": is_active,
        "character_id": character_id,
        "unlocked_at_dt": unlocked_at_dt,
    }
    new_player_characters = models.PlayerCharacters(**record_to_be_added)
    db.add(new_player_characters)
    db.commit()
    db.refresh(new_player_characters)
    player_characters_inserted_record = new_player_characters.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_characters_inserted_record": player_characters_inserted_record
        },
    }
    return res


async def put_player_characters_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerCharactersId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    character_id: Union[int, float] = raw_data.character_id
    unlocked_at_dt: str = convert_to_datetime(raw_data.unlocked_at_dt)
    is_active: Union[int, float] = raw_data.is_active

    query = db.query(models.PlayerCharacters)
    query = query.filter(and_(models.PlayerCharacters.id == id))
    player_characters_edited_record = query.first()

    if player_characters_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "character_id": character_id,
            "unlocked_at_dt": unlocked_at_dt,
        }.items():
            setattr(player_characters_edited_record, key, value)

        db.commit()

        db.refresh(player_characters_edited_record)

        player_characters_edited_record = (
            player_characters_edited_record.to_dict()
            if hasattr(player_characters_edited_record, "to_dict")
            else vars(player_characters_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_characters_edited_record": player_characters_edited_record},
    }
    return res


async def delete_player_characters_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerCharacters)
    query = query.filter(and_(models.PlayerCharacters.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_characters_deleted = record_to_delete.to_dict()
    else:
        player_characters_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_characters_deleted": player_characters_deleted},
    }
    return res


async def get_player_friends_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerFriends)
    query = query.filter(and_(models.PlayerFriends.id == id))

    player_friends_one = query.first()

    player_friends_one = (
        (
            player_friends_one.to_dict()
            if hasattr(player_friends_one, "to_dict")
            else vars(player_friends_one)
        )
        if player_friends_one
        else player_friends_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_friends_one": player_friends_one},
    }
    return res


async def post_player_friends(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerFriends,
):
    user_id: Union[int, float] = raw_data.user_id
    friend_user_id: Union[int, float] = raw_data.friend_user_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "friend_user_id": friend_user_id,
    }
    new_player_friends = models.PlayerFriends(**record_to_be_added)
    db.add(new_player_friends)
    db.commit()
    db.refresh(new_player_friends)
    player_friends_inserted_record = new_player_friends.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_friends_inserted_record": player_friends_inserted_record},
    }
    return res


async def put_player_friends_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerFriendsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    friend_user_id: Union[int, float] = raw_data.friend_user_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PlayerFriends)
    query = query.filter(and_(models.PlayerFriends.id == id))
    player_friends_edited_record = query.first()

    if player_friends_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "friend_user_id": friend_user_id,
        }.items():
            setattr(player_friends_edited_record, key, value)

        db.commit()

        db.refresh(player_friends_edited_record)

        player_friends_edited_record = (
            player_friends_edited_record.to_dict()
            if hasattr(player_friends_edited_record, "to_dict")
            else vars(player_friends_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_friends_edited_record": player_friends_edited_record},
    }
    return res


async def delete_player_friends_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerFriends)
    query = query.filter(and_(models.PlayerFriends.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_friends_deleted = record_to_delete.to_dict()
    else:
        player_friends_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_friends_deleted": player_friends_deleted},
    }
    return res


async def put_cars_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCarsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    model_name: str = raw_data.model_name
    brand_inspiration: str = raw_data.brand_inspiration
    performance_tier: Union[int, float] = raw_data.performance_tier
    paint_color: str = raw_data.paint_color
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Cars)
    query = query.filter(and_(models.Cars.id == id))
    cars_edited_record = query.first()

    if cars_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "model_name": model_name,
            "paint_color": paint_color,
            "created_at_dt": created_at_dt,
            "performance_tier": performance_tier,
            "brand_inspiration": brand_inspiration,
        }.items():
            setattr(cars_edited_record, key, value)

        db.commit()

        db.refresh(cars_edited_record)

        cars_edited_record = (
            cars_edited_record.to_dict()
            if hasattr(cars_edited_record, "to_dict")
            else vars(cars_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cars_edited_record": cars_edited_record},
    }
    return res


async def delete_cars_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Cars)
    query = query.filter(and_(models.Cars.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cars_deleted = record_to_delete.to_dict()
    else:
        cars_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cars_deleted": cars_deleted},
    }
    return res


async def delete_player_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerProfiles)
    query = query.filter(and_(models.PlayerProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_profiles_deleted = record_to_delete.to_dict()
    else:
        player_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_profiles_deleted": player_profiles_deleted},
    }
    return res


async def get_player_mission_progress_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerMissionProgress)
    query = query.filter(and_(models.PlayerMissionProgress.id == id))

    player_mission_progress_one = query.first()

    player_mission_progress_one = (
        (
            player_mission_progress_one.to_dict()
            if hasattr(player_mission_progress_one, "to_dict")
            else vars(player_mission_progress_one)
        )
        if player_mission_progress_one
        else player_mission_progress_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_mission_progress_one": player_mission_progress_one},
    }
    return res


async def post_player_mission_progress(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerMissionProgress,
):
    user_id: Union[int, float] = raw_data.user_id
    mission_id: Union[int, float] = raw_data.mission_id
    status: str = raw_data.status
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    attempts: Union[int, float] = raw_data.attempts
    best_time_ms: Union[int, float] = raw_data.best_time_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "attempts": attempts,
        "mission_id": mission_id,
        "best_time_ms": best_time_ms,
        "created_at_dt": created_at_dt,
        "completed_at_dt": completed_at_dt,
    }
    new_player_mission_progress = models.PlayerMissionProgress(**record_to_be_added)
    db.add(new_player_mission_progress)
    db.commit()
    db.refresh(new_player_mission_progress)
    player_mission_progress_inserted_record = new_player_mission_progress.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_mission_progress_inserted_record": player_mission_progress_inserted_record
        },
    }
    return res


async def put_player_mission_progress_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerMissionProgressId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    mission_id: Union[int, float] = raw_data.mission_id
    status: str = raw_data.status
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    attempts: Union[int, float] = raw_data.attempts
    best_time_ms: Union[int, float] = raw_data.best_time_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PlayerMissionProgress)
    query = query.filter(and_(models.PlayerMissionProgress.id == id))
    player_mission_progress_edited_record = query.first()

    if player_mission_progress_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "attempts": attempts,
            "mission_id": mission_id,
            "best_time_ms": best_time_ms,
            "created_at_dt": created_at_dt,
            "completed_at_dt": completed_at_dt,
        }.items():
            setattr(player_mission_progress_edited_record, key, value)

        db.commit()

        db.refresh(player_mission_progress_edited_record)

        player_mission_progress_edited_record = (
            player_mission_progress_edited_record.to_dict()
            if hasattr(player_mission_progress_edited_record, "to_dict")
            else vars(player_mission_progress_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_mission_progress_edited_record": player_mission_progress_edited_record
        },
    }
    return res


async def delete_player_mission_progress_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerMissionProgress)
    query = query.filter(and_(models.PlayerMissionProgress.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_mission_progress_deleted = record_to_delete.to_dict()
    else:
        player_mission_progress_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_mission_progress_deleted": player_mission_progress_deleted},
    }
    return res


async def get_player_achievements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerAchievements)
    query = query.filter(and_(models.PlayerAchievements.id == id))

    player_achievements_one = query.first()

    player_achievements_one = (
        (
            player_achievements_one.to_dict()
            if hasattr(player_achievements_one, "to_dict")
            else vars(player_achievements_one)
        )
        if player_achievements_one
        else player_achievements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_achievements_one": player_achievements_one},
    }
    return res


async def post_player_achievements(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerAchievements,
):
    user_id: Union[int, float] = raw_data.user_id
    achievement_key: str = raw_data.achievement_key
    achievement_name: str = raw_data.achievement_name
    description: str = raw_data.description
    xp_reward: Union[int, float] = raw_data.xp_reward
    currency_reward: Union[int, float] = raw_data.currency_reward
    unlocked_at_dt: str = convert_to_datetime(raw_data.unlocked_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "xp_reward": xp_reward,
        "description": description,
        "unlocked_at_dt": unlocked_at_dt,
        "achievement_key": achievement_key,
        "currency_reward": currency_reward,
        "achievement_name": achievement_name,
    }
    new_player_achievements = models.PlayerAchievements(**record_to_be_added)
    db.add(new_player_achievements)
    db.commit()
    db.refresh(new_player_achievements)
    player_achievements_inserted_record = new_player_achievements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_achievements_inserted_record": player_achievements_inserted_record
        },
    }
    return res


async def put_player_achievements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerAchievementsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    achievement_key: str = raw_data.achievement_key
    achievement_name: str = raw_data.achievement_name
    description: str = raw_data.description
    xp_reward: Union[int, float] = raw_data.xp_reward
    currency_reward: Union[int, float] = raw_data.currency_reward
    unlocked_at_dt: str = convert_to_datetime(raw_data.unlocked_at_dt)

    query = db.query(models.PlayerAchievements)
    query = query.filter(and_(models.PlayerAchievements.id == id))
    player_achievements_edited_record = query.first()

    if player_achievements_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "xp_reward": xp_reward,
            "description": description,
            "unlocked_at_dt": unlocked_at_dt,
            "achievement_key": achievement_key,
            "currency_reward": currency_reward,
            "achievement_name": achievement_name,
        }.items():
            setattr(player_achievements_edited_record, key, value)

        db.commit()

        db.refresh(player_achievements_edited_record)

        player_achievements_edited_record = (
            player_achievements_edited_record.to_dict()
            if hasattr(player_achievements_edited_record, "to_dict")
            else vars(player_achievements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_achievements_edited_record": player_achievements_edited_record
        },
    }
    return res


async def delete_player_achievements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerAchievements)
    query = query.filter(and_(models.PlayerAchievements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_achievements_deleted = record_to_delete.to_dict()
    else:
        player_achievements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_achievements_deleted": player_achievements_deleted},
    }
    return res


async def get_leaderboard_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))

    leaderboard_entries_one = query.first()

    leaderboard_entries_one = (
        (
            leaderboard_entries_one.to_dict()
            if hasattr(leaderboard_entries_one, "to_dict")
            else vars(leaderboard_entries_one)
        )
        if leaderboard_entries_one
        else leaderboard_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_one": leaderboard_entries_one},
    }
    return res


async def post_leaderboard_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaderboardEntries,
):
    user_id: Union[int, float] = raw_data.user_id
    map_id: Union[int, float] = raw_data.map_id
    race_mode_id: Union[int, float] = raw_data.race_mode_id
    season_id: Union[int, float] = raw_data.season_id
    scope: str = raw_data.scope
    best_lap_time_ms: Union[int, float] = raw_data.best_lap_time_ms
    best_drift_score: Union[int, float] = raw_data.best_drift_score
    total_wins: Union[int, float] = raw_data.total_wins
    total_races: Union[int, float] = raw_data.total_races
    police_escape_streak: Union[int, float] = raw_data.police_escape_streak
    rank_points: Union[int, float] = raw_data.rank_points
    rank_position: Union[int, float] = raw_data.rank_position
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "scope": scope,
        "map_id": map_id,
        "user_id": user_id,
        "season_id": season_id,
        "total_wins": total_wins,
        "rank_points": rank_points,
        "total_races": total_races,
        "race_mode_id": race_mode_id,
        "created_at_dt": created_at_dt,
        "rank_position": rank_position,
        "updated_at_dt": updated_at_dt,
        "best_drift_score": best_drift_score,
        "best_lap_time_ms": best_lap_time_ms,
        "police_escape_streak": police_escape_streak,
    }
    new_leaderboard_entries = models.LeaderboardEntries(**record_to_be_added)
    db.add(new_leaderboard_entries)
    db.commit()
    db.refresh(new_leaderboard_entries)
    leaderboard_entries_inserted_record = new_leaderboard_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "leaderboard_entries_inserted_record": leaderboard_entries_inserted_record
        },
    }
    return res


async def put_leaderboard_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaderboardEntriesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    map_id: Union[int, float] = raw_data.map_id
    race_mode_id: Union[int, float] = raw_data.race_mode_id
    season_id: Union[int, float] = raw_data.season_id
    scope: str = raw_data.scope
    best_lap_time_ms: Union[int, float] = raw_data.best_lap_time_ms
    best_drift_score: Union[int, float] = raw_data.best_drift_score
    total_wins: Union[int, float] = raw_data.total_wins
    total_races: Union[int, float] = raw_data.total_races
    police_escape_streak: Union[int, float] = raw_data.police_escape_streak
    rank_points: Union[int, float] = raw_data.rank_points
    rank_position: Union[int, float] = raw_data.rank_position
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))
    leaderboard_entries_edited_record = query.first()

    if leaderboard_entries_edited_record:
        for key, value in {
            "id": id,
            "scope": scope,
            "map_id": map_id,
            "user_id": user_id,
            "season_id": season_id,
            "total_wins": total_wins,
            "rank_points": rank_points,
            "total_races": total_races,
            "race_mode_id": race_mode_id,
            "created_at_dt": created_at_dt,
            "rank_position": rank_position,
            "updated_at_dt": updated_at_dt,
            "best_drift_score": best_drift_score,
            "best_lap_time_ms": best_lap_time_ms,
            "police_escape_streak": police_escape_streak,
        }.items():
            setattr(leaderboard_entries_edited_record, key, value)

        db.commit()

        db.refresh(leaderboard_entries_edited_record)

        leaderboard_entries_edited_record = (
            leaderboard_entries_edited_record.to_dict()
            if hasattr(leaderboard_entries_edited_record, "to_dict")
            else vars(leaderboard_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "leaderboard_entries_edited_record": leaderboard_entries_edited_record
        },
    }
    return res


async def delete_leaderboard_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leaderboard_entries_deleted = record_to_delete.to_dict()
    else:
        leaderboard_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_deleted": leaderboard_entries_deleted},
    }
    return res


async def get_player_season_rewards_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerSeasonRewards)
    query = query.filter(and_(models.PlayerSeasonRewards.id == id))

    player_season_rewards_one = query.first()

    player_season_rewards_one = (
        (
            player_season_rewards_one.to_dict()
            if hasattr(player_season_rewards_one, "to_dict")
            else vars(player_season_rewards_one)
        )
        if player_season_rewards_one
        else player_season_rewards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_season_rewards_one": player_season_rewards_one},
    }
    return res


async def post_player_season_rewards(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerSeasonRewards,
):
    user_id: Union[int, float] = raw_data.user_id
    season_id: Union[int, float] = raw_data.season_id
    rank_tier_achieved: str = raw_data.rank_tier_achieved
    reward_claimed: Union[int, float] = raw_data.reward_claimed
    claimed_at_dt: str = convert_to_datetime(raw_data.claimed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "season_id": season_id,
        "claimed_at_dt": claimed_at_dt,
        "created_at_dt": created_at_dt,
        "reward_claimed": reward_claimed,
        "rank_tier_achieved": rank_tier_achieved,
    }
    new_player_season_rewards = models.PlayerSeasonRewards(**record_to_be_added)
    db.add(new_player_season_rewards)
    db.commit()
    db.refresh(new_player_season_rewards)
    player_season_rewards_inserted_record = new_player_season_rewards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_season_rewards_inserted_record": player_season_rewards_inserted_record
        },
    }
    return res


async def put_player_season_rewards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerSeasonRewardsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    season_id: Union[int, float] = raw_data.season_id
    rank_tier_achieved: str = raw_data.rank_tier_achieved
    reward_claimed: Union[int, float] = raw_data.reward_claimed
    claimed_at_dt: str = convert_to_datetime(raw_data.claimed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PlayerSeasonRewards)
    query = query.filter(and_(models.PlayerSeasonRewards.id == id))
    player_season_rewards_edited_record = query.first()

    if player_season_rewards_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "season_id": season_id,
            "claimed_at_dt": claimed_at_dt,
            "created_at_dt": created_at_dt,
            "reward_claimed": reward_claimed,
            "rank_tier_achieved": rank_tier_achieved,
        }.items():
            setattr(player_season_rewards_edited_record, key, value)

        db.commit()

        db.refresh(player_season_rewards_edited_record)

        player_season_rewards_edited_record = (
            player_season_rewards_edited_record.to_dict()
            if hasattr(player_season_rewards_edited_record, "to_dict")
            else vars(player_season_rewards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "player_season_rewards_edited_record": player_season_rewards_edited_record
        },
    }
    return res


async def delete_player_season_rewards_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerSeasonRewards)
    query = query.filter(and_(models.PlayerSeasonRewards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_season_rewards_deleted = record_to_delete.to_dict()
    else:
        player_season_rewards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_season_rewards_deleted": player_season_rewards_deleted},
    }
    return res


async def get_rank_seasons(
    request: Request,
    db: Session,
):

    query = db.query(models.RankSeasons)

    rank_seasons_all = query.all()
    rank_seasons_all = (
        [new_data.to_dict() for new_data in rank_seasons_all]
        if rank_seasons_all
        else rank_seasons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_seasons_all": rank_seasons_all},
    }
    return res


async def get_maps_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Maps)
    query = query.filter(and_(models.Maps.id == id))

    maps_one = query.first()

    maps_one = (
        (maps_one.to_dict() if hasattr(maps_one, "to_dict") else vars(maps_one))
        if maps_one
        else maps_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maps_one": maps_one},
    }
    return res


async def post_maps(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaps,
):
    map_key: str = raw_data.map_key
    display_name: str = raw_data.display_name
    biome_type: str = raw_data.biome_type
    weather_pattern: str = raw_data.weather_pattern
    difficulty_rating: Union[int, float] = raw_data.difficulty_rating
    traffic_density: str = raw_data.traffic_density
    is_active: Union[int, float] = raw_data.is_active
    preview_video_url: str = raw_data.preview_video_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "map_key": map_key,
        "is_active": is_active,
        "biome_type": biome_type,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "traffic_density": traffic_density,
        "weather_pattern": weather_pattern,
        "difficulty_rating": difficulty_rating,
        "preview_video_url": preview_video_url,
    }
    new_maps = models.Maps(**record_to_be_added)
    db.add(new_maps)
    db.commit()
    db.refresh(new_maps)
    maps_inserted_record = new_maps.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maps_inserted_record": maps_inserted_record},
    }
    return res


async def put_maps_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMapsId,
):
    id: str = raw_data.id
    map_key: str = raw_data.map_key
    display_name: str = raw_data.display_name
    biome_type: str = raw_data.biome_type
    weather_pattern: str = raw_data.weather_pattern
    difficulty_rating: Union[int, float] = raw_data.difficulty_rating
    traffic_density: str = raw_data.traffic_density
    is_active: Union[int, float] = raw_data.is_active
    preview_video_url: str = raw_data.preview_video_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Maps)
    query = query.filter(and_(models.Maps.id == id))
    maps_edited_record = query.first()

    if maps_edited_record:
        for key, value in {
            "id": id,
            "map_key": map_key,
            "is_active": is_active,
            "biome_type": biome_type,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "traffic_density": traffic_density,
            "weather_pattern": weather_pattern,
            "difficulty_rating": difficulty_rating,
            "preview_video_url": preview_video_url,
        }.items():
            setattr(maps_edited_record, key, value)

        db.commit()

        db.refresh(maps_edited_record)

        maps_edited_record = (
            maps_edited_record.to_dict()
            if hasattr(maps_edited_record, "to_dict")
            else vars(maps_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maps_edited_record": maps_edited_record},
    }
    return res


async def delete_maps_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Maps)
    query = query.filter(and_(models.Maps.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        maps_deleted = record_to_delete.to_dict()
    else:
        maps_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maps_deleted": maps_deleted},
    }
    return res


async def get_race_session_results(
    request: Request,
    db: Session,
):

    query = db.query(models.RaceSessionResults)

    race_session_results_all = query.all()
    race_session_results_all = (
        [new_data.to_dict() for new_data in race_session_results_all]
        if race_session_results_all
        else race_session_results_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_session_results_all": race_session_results_all},
    }
    return res


async def get_multiplayer_lobbies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MultiplayerLobbies)
    query = query.filter(and_(models.MultiplayerLobbies.id == id))

    multiplayer_lobbies_one = query.first()

    multiplayer_lobbies_one = (
        (
            multiplayer_lobbies_one.to_dict()
            if hasattr(multiplayer_lobbies_one, "to_dict")
            else vars(multiplayer_lobbies_one)
        )
        if multiplayer_lobbies_one
        else multiplayer_lobbies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"multiplayer_lobbies_one": multiplayer_lobbies_one},
    }
    return res


async def post_multiplayer_lobbies(
    request: Request,
    db: Session,
    raw_data: schemas.PostMultiplayerLobbies,
):
    host_user_id: Union[int, float] = raw_data.host_user_id
    map_id: Union[int, float] = raw_data.map_id
    race_mode_id: Union[int, float] = raw_data.race_mode_id
    lobby_status: str = raw_data.lobby_status
    max_players: Union[int, float] = raw_data.max_players
    current_players: Union[int, float] = raw_data.current_players
    is_private: Union[int, float] = raw_data.is_private
    invite_code: str = raw_data.invite_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "map_id": map_id,
        "is_private": is_private,
        "invite_code": invite_code,
        "max_players": max_players,
        "host_user_id": host_user_id,
        "lobby_status": lobby_status,
        "race_mode_id": race_mode_id,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "current_players": current_players,
    }
    new_multiplayer_lobbies = models.MultiplayerLobbies(**record_to_be_added)
    db.add(new_multiplayer_lobbies)
    db.commit()
    db.refresh(new_multiplayer_lobbies)
    multiplayer_lobbies_inserted_record = new_multiplayer_lobbies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "multiplayer_lobbies_inserted_record": multiplayer_lobbies_inserted_record
        },
    }
    return res


async def put_multiplayer_lobbies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMultiplayerLobbiesId,
):
    id: str = raw_data.id
    host_user_id: Union[int, float] = raw_data.host_user_id
    map_id: Union[int, float] = raw_data.map_id
    race_mode_id: Union[int, float] = raw_data.race_mode_id
    lobby_status: str = raw_data.lobby_status
    max_players: Union[int, float] = raw_data.max_players
    current_players: Union[int, float] = raw_data.current_players
    is_private: Union[int, float] = raw_data.is_private
    invite_code: str = raw_data.invite_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.MultiplayerLobbies)
    query = query.filter(and_(models.MultiplayerLobbies.id == id))
    multiplayer_lobbies_edited_record = query.first()

    if multiplayer_lobbies_edited_record:
        for key, value in {
            "id": id,
            "map_id": map_id,
            "is_private": is_private,
            "invite_code": invite_code,
            "max_players": max_players,
            "host_user_id": host_user_id,
            "lobby_status": lobby_status,
            "race_mode_id": race_mode_id,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "current_players": current_players,
        }.items():
            setattr(multiplayer_lobbies_edited_record, key, value)

        db.commit()

        db.refresh(multiplayer_lobbies_edited_record)

        multiplayer_lobbies_edited_record = (
            multiplayer_lobbies_edited_record.to_dict()
            if hasattr(multiplayer_lobbies_edited_record, "to_dict")
            else vars(multiplayer_lobbies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "multiplayer_lobbies_edited_record": multiplayer_lobbies_edited_record
        },
    }
    return res


async def delete_multiplayer_lobbies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MultiplayerLobbies)
    query = query.filter(and_(models.MultiplayerLobbies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        multiplayer_lobbies_deleted = record_to_delete.to_dict()
    else:
        multiplayer_lobbies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"multiplayer_lobbies_deleted": multiplayer_lobbies_deleted},
    }
    return res


async def get_leaderboard_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Leaderboard)
    query = query.filter(and_(models.Leaderboard.id == id))

    leaderboard_one = query.first()

    leaderboard_one = (
        (
            leaderboard_one.to_dict()
            if hasattr(leaderboard_one, "to_dict")
            else vars(leaderboard_one)
        )
        if leaderboard_one
        else leaderboard_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_one": leaderboard_one},
    }
    return res


async def post_leaderboard(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaderboard,
):
    user_id: Union[int, float] = raw_data.user_id
    total_wins: Union[int, float] = raw_data.total_wins
    best_lap_ms: Union[int, float] = raw_data.best_lap_ms
    rank_points: Union[int, float] = raw_data.rank_points
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "total_wins": total_wins,
        "best_lap_ms": best_lap_ms,
        "rank_points": rank_points,
        "created_at_dt": created_at_dt,
    }
    new_leaderboard = models.Leaderboard(**record_to_be_added)
    db.add(new_leaderboard)
    db.commit()
    db.refresh(new_leaderboard)
    leaderboard_inserted_record = new_leaderboard.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_inserted_record": leaderboard_inserted_record},
    }
    return res


async def put_leaderboard_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaderboardId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    total_wins: Union[int, float] = raw_data.total_wins
    best_lap_ms: Union[int, float] = raw_data.best_lap_ms
    rank_points: Union[int, float] = raw_data.rank_points
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Leaderboard)
    query = query.filter(and_(models.Leaderboard.id == id))
    leaderboard_edited_record = query.first()

    if leaderboard_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "total_wins": total_wins,
            "best_lap_ms": best_lap_ms,
            "rank_points": rank_points,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(leaderboard_edited_record, key, value)

        db.commit()

        db.refresh(leaderboard_edited_record)

        leaderboard_edited_record = (
            leaderboard_edited_record.to_dict()
            if hasattr(leaderboard_edited_record, "to_dict")
            else vars(leaderboard_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_edited_record": leaderboard_edited_record},
    }
    return res


async def delete_leaderboard_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Leaderboard)
    query = query.filter(and_(models.Leaderboard.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leaderboard_deleted = record_to_delete.to_dict()
    else:
        leaderboard_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_deleted": leaderboard_deleted},
    }
    return res


async def get_drift_challenge_scores_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DriftChallengeScores)
    query = query.filter(and_(models.DriftChallengeScores.id == id))

    drift_challenge_scores_one = query.first()

    drift_challenge_scores_one = (
        (
            drift_challenge_scores_one.to_dict()
            if hasattr(drift_challenge_scores_one, "to_dict")
            else vars(drift_challenge_scores_one)
        )
        if drift_challenge_scores_one
        else drift_challenge_scores_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_challenge_scores_one": drift_challenge_scores_one},
    }
    return res


async def post_drift_challenge_scores(
    request: Request,
    db: Session,
    raw_data: schemas.PostDriftChallengeScores,
):
    user_id: Union[int, float] = raw_data.user_id
    map_id: Union[int, float] = raw_data.map_id
    car_id: Union[int, float] = raw_data.car_id
    character_id: Union[int, float] = raw_data.character_id
    score: Union[int, float] = raw_data.score
    max_angle_degrees: float = raw_data.max_angle_degrees
    longest_chain: Union[int, float] = raw_data.longest_chain
    session_duration_ms: Union[int, float] = raw_data.session_duration_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "score": score,
        "car_id": car_id,
        "map_id": map_id,
        "user_id": user_id,
        "character_id": character_id,
        "created_at_dt": created_at_dt,
        "longest_chain": longest_chain,
        "max_angle_degrees": max_angle_degrees,
        "session_duration_ms": session_duration_ms,
    }
    new_drift_challenge_scores = models.DriftChallengeScores(**record_to_be_added)
    db.add(new_drift_challenge_scores)
    db.commit()
    db.refresh(new_drift_challenge_scores)
    drift_challenge_scores_inserted_record = new_drift_challenge_scores.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "drift_challenge_scores_inserted_record": drift_challenge_scores_inserted_record
        },
    }
    return res


async def put_drift_challenge_scores_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDriftChallengeScoresId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    map_id: Union[int, float] = raw_data.map_id
    car_id: Union[int, float] = raw_data.car_id
    character_id: Union[int, float] = raw_data.character_id
    score: Union[int, float] = raw_data.score
    max_angle_degrees: float = raw_data.max_angle_degrees
    longest_chain: Union[int, float] = raw_data.longest_chain
    session_duration_ms: Union[int, float] = raw_data.session_duration_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DriftChallengeScores)
    query = query.filter(and_(models.DriftChallengeScores.id == id))
    drift_challenge_scores_edited_record = query.first()

    if drift_challenge_scores_edited_record:
        for key, value in {
            "id": id,
            "score": score,
            "car_id": car_id,
            "map_id": map_id,
            "user_id": user_id,
            "character_id": character_id,
            "created_at_dt": created_at_dt,
            "longest_chain": longest_chain,
            "max_angle_degrees": max_angle_degrees,
            "session_duration_ms": session_duration_ms,
        }.items():
            setattr(drift_challenge_scores_edited_record, key, value)

        db.commit()

        db.refresh(drift_challenge_scores_edited_record)

        drift_challenge_scores_edited_record = (
            drift_challenge_scores_edited_record.to_dict()
            if hasattr(drift_challenge_scores_edited_record, "to_dict")
            else vars(drift_challenge_scores_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "drift_challenge_scores_edited_record": drift_challenge_scores_edited_record
        },
    }
    return res


async def delete_drift_challenge_scores_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DriftChallengeScores)
    query = query.filter(and_(models.DriftChallengeScores.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        drift_challenge_scores_deleted = record_to_delete.to_dict()
    else:
        drift_challenge_scores_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_challenge_scores_deleted": drift_challenge_scores_deleted},
    }
    return res


async def get_police_chase_records_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PoliceChaseRecords)
    query = query.filter(and_(models.PoliceChaseRecords.id == id))

    police_chase_records_one = query.first()

    police_chase_records_one = (
        (
            police_chase_records_one.to_dict()
            if hasattr(police_chase_records_one, "to_dict")
            else vars(police_chase_records_one)
        )
        if police_chase_records_one
        else police_chase_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"police_chase_records_one": police_chase_records_one},
    }
    return res


async def post_police_chase_records(
    request: Request,
    db: Session,
    raw_data: schemas.PostPoliceChaseRecords,
):
    user_id: Union[int, float] = raw_data.user_id
    map_id: Union[int, float] = raw_data.map_id
    character_id: Union[int, float] = raw_data.character_id
    car_id: Union[int, float] = raw_data.car_id
    max_stars_reached: Union[int, float] = raw_data.max_stars_reached
    escaped: Union[int, float] = raw_data.escaped
    duration_ms: Union[int, float] = raw_data.duration_ms
    cops_evaded: Union[int, float] = raw_data.cops_evaded
    roadblocks_passed: Union[int, float] = raw_data.roadblocks_passed
    xp_earned: Union[int, float] = raw_data.xp_earned
    currency_earned: Union[int, float] = raw_data.currency_earned
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "car_id": car_id,
        "map_id": map_id,
        "escaped": escaped,
        "user_id": user_id,
        "xp_earned": xp_earned,
        "cops_evaded": cops_evaded,
        "duration_ms": duration_ms,
        "character_id": character_id,
        "created_at_dt": created_at_dt,
        "currency_earned": currency_earned,
        "max_stars_reached": max_stars_reached,
        "roadblocks_passed": roadblocks_passed,
    }
    new_police_chase_records = models.PoliceChaseRecords(**record_to_be_added)
    db.add(new_police_chase_records)
    db.commit()
    db.refresh(new_police_chase_records)
    police_chase_records_inserted_record = new_police_chase_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "police_chase_records_inserted_record": police_chase_records_inserted_record
        },
    }
    return res


async def put_police_chase_records_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPoliceChaseRecordsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    map_id: Union[int, float] = raw_data.map_id
    character_id: Union[int, float] = raw_data.character_id
    car_id: Union[int, float] = raw_data.car_id
    max_stars_reached: Union[int, float] = raw_data.max_stars_reached
    escaped: Union[int, float] = raw_data.escaped
    duration_ms: Union[int, float] = raw_data.duration_ms
    cops_evaded: Union[int, float] = raw_data.cops_evaded
    roadblocks_passed: Union[int, float] = raw_data.roadblocks_passed
    xp_earned: Union[int, float] = raw_data.xp_earned
    currency_earned: Union[int, float] = raw_data.currency_earned
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PoliceChaseRecords)
    query = query.filter(and_(models.PoliceChaseRecords.id == id))
    police_chase_records_edited_record = query.first()

    if police_chase_records_edited_record:
        for key, value in {
            "id": id,
            "car_id": car_id,
            "map_id": map_id,
            "escaped": escaped,
            "user_id": user_id,
            "xp_earned": xp_earned,
            "cops_evaded": cops_evaded,
            "duration_ms": duration_ms,
            "character_id": character_id,
            "created_at_dt": created_at_dt,
            "currency_earned": currency_earned,
            "max_stars_reached": max_stars_reached,
            "roadblocks_passed": roadblocks_passed,
        }.items():
            setattr(police_chase_records_edited_record, key, value)

        db.commit()

        db.refresh(police_chase_records_edited_record)

        police_chase_records_edited_record = (
            police_chase_records_edited_record.to_dict()
            if hasattr(police_chase_records_edited_record, "to_dict")
            else vars(police_chase_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "police_chase_records_edited_record": police_chase_records_edited_record
        },
    }
    return res


async def delete_police_chase_records_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PoliceChaseRecords)
    query = query.filter(and_(models.PoliceChaseRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        police_chase_records_deleted = record_to_delete.to_dict()
    else:
        police_chase_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"police_chase_records_deleted": police_chase_records_deleted},
    }
    return res


async def get_lobby_participants_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LobbyParticipants)
    query = query.filter(and_(models.LobbyParticipants.id == id))

    lobby_participants_one = query.first()

    lobby_participants_one = (
        (
            lobby_participants_one.to_dict()
            if hasattr(lobby_participants_one, "to_dict")
            else vars(lobby_participants_one)
        )
        if lobby_participants_one
        else lobby_participants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lobby_participants_one": lobby_participants_one},
    }
    return res


async def post_lobby_participants(
    request: Request,
    db: Session,
    raw_data: schemas.PostLobbyParticipants,
):
    lobby_id: Union[int, float] = raw_data.lobby_id
    user_id: Union[int, float] = raw_data.user_id
    car_id: Union[int, float] = raw_data.car_id
    character_id: Union[int, float] = raw_data.character_id
    is_ready: Union[int, float] = raw_data.is_ready
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "car_id": car_id,
        "user_id": user_id,
        "is_ready": is_ready,
        "lobby_id": lobby_id,
        "character_id": character_id,
        "joined_at_dt": joined_at_dt,
    }
    new_lobby_participants = models.LobbyParticipants(**record_to_be_added)
    db.add(new_lobby_participants)
    db.commit()
    db.refresh(new_lobby_participants)
    lobby_participants_inserted_record = new_lobby_participants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "lobby_participants_inserted_record": lobby_participants_inserted_record
        },
    }
    return res


async def put_lobby_participants_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLobbyParticipantsId,
):
    id: str = raw_data.id
    lobby_id: Union[int, float] = raw_data.lobby_id
    user_id: Union[int, float] = raw_data.user_id
    car_id: Union[int, float] = raw_data.car_id
    character_id: Union[int, float] = raw_data.character_id
    is_ready: Union[int, float] = raw_data.is_ready
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.LobbyParticipants)
    query = query.filter(and_(models.LobbyParticipants.id == id))
    lobby_participants_edited_record = query.first()

    if lobby_participants_edited_record:
        for key, value in {
            "id": id,
            "car_id": car_id,
            "user_id": user_id,
            "is_ready": is_ready,
            "lobby_id": lobby_id,
            "character_id": character_id,
            "joined_at_dt": joined_at_dt,
        }.items():
            setattr(lobby_participants_edited_record, key, value)

        db.commit()

        db.refresh(lobby_participants_edited_record)

        lobby_participants_edited_record = (
            lobby_participants_edited_record.to_dict()
            if hasattr(lobby_participants_edited_record, "to_dict")
            else vars(lobby_participants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lobby_participants_edited_record": lobby_participants_edited_record},
    }
    return res


async def delete_lobby_participants_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LobbyParticipants)
    query = query.filter(and_(models.LobbyParticipants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lobby_participants_deleted = record_to_delete.to_dict()
    else:
        lobby_participants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lobby_participants_deleted": lobby_participants_deleted},
    }
    return res


async def get_player_inventory_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerInventory)
    query = query.filter(and_(models.PlayerInventory.id == id))

    player_inventory_one = query.first()

    player_inventory_one = (
        (
            player_inventory_one.to_dict()
            if hasattr(player_inventory_one, "to_dict")
            else vars(player_inventory_one)
        )
        if player_inventory_one
        else player_inventory_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_inventory_one": player_inventory_one},
    }
    return res


async def post_player_inventory(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlayerInventory,
):
    user_id: Union[int, float] = raw_data.user_id
    cosmetic_item_id: Union[int, float] = raw_data.cosmetic_item_id
    acquired_at_dt: str = convert_to_datetime(raw_data.acquired_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "acquired_at_dt": acquired_at_dt,
        "cosmetic_item_id": cosmetic_item_id,
    }
    new_player_inventory = models.PlayerInventory(**record_to_be_added)
    db.add(new_player_inventory)
    db.commit()
    db.refresh(new_player_inventory)
    player_inventory_inserted_record = new_player_inventory.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_inventory_inserted_record": player_inventory_inserted_record},
    }
    return res


async def put_player_inventory_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlayerInventoryId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    cosmetic_item_id: Union[int, float] = raw_data.cosmetic_item_id
    acquired_at_dt: str = convert_to_datetime(raw_data.acquired_at_dt)

    query = db.query(models.PlayerInventory)
    query = query.filter(and_(models.PlayerInventory.id == id))
    player_inventory_edited_record = query.first()

    if player_inventory_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "acquired_at_dt": acquired_at_dt,
            "cosmetic_item_id": cosmetic_item_id,
        }.items():
            setattr(player_inventory_edited_record, key, value)

        db.commit()

        db.refresh(player_inventory_edited_record)

        player_inventory_edited_record = (
            player_inventory_edited_record.to_dict()
            if hasattr(player_inventory_edited_record, "to_dict")
            else vars(player_inventory_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_inventory_edited_record": player_inventory_edited_record},
    }
    return res


async def delete_player_inventory_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlayerInventory)
    query = query.filter(and_(models.PlayerInventory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        player_inventory_deleted = record_to_delete.to_dict()
    else:
        player_inventory_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"player_inventory_deleted": player_inventory_deleted},
    }
    return res


async def get_cosmetic_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CosmeticItems)
    query = query.filter(and_(models.CosmeticItems.id == id))

    cosmetic_items_one = query.first()

    cosmetic_items_one = (
        (
            cosmetic_items_one.to_dict()
            if hasattr(cosmetic_items_one, "to_dict")
            else vars(cosmetic_items_one)
        )
        if cosmetic_items_one
        else cosmetic_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cosmetic_items_one": cosmetic_items_one},
    }
    return res


async def post_cosmetic_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostCosmeticItems,
):
    item_type: str = raw_data.item_type
    item_name: str = raw_data.item_name
    unlock_cost: Union[int, float] = raw_data.unlock_cost
    rarity_tier: str = raw_data.rarity_tier
    preview_image_url: str = raw_data.preview_image_url
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "item_name": item_name,
        "item_type": item_type,
        "rarity_tier": rarity_tier,
        "unlock_cost": unlock_cost,
        "created_at_dt": created_at_dt,
        "preview_image_url": preview_image_url,
    }
    new_cosmetic_items = models.CosmeticItems(**record_to_be_added)
    db.add(new_cosmetic_items)
    db.commit()
    db.refresh(new_cosmetic_items)
    cosmetic_items_inserted_record = new_cosmetic_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cosmetic_items_inserted_record": cosmetic_items_inserted_record},
    }
    return res


async def put_cosmetic_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCosmeticItemsId,
):
    id: str = raw_data.id
    item_type: str = raw_data.item_type
    item_name: str = raw_data.item_name
    unlock_cost: Union[int, float] = raw_data.unlock_cost
    rarity_tier: str = raw_data.rarity_tier
    preview_image_url: str = raw_data.preview_image_url
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CosmeticItems)
    query = query.filter(and_(models.CosmeticItems.id == id))
    cosmetic_items_edited_record = query.first()

    if cosmetic_items_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "item_name": item_name,
            "item_type": item_type,
            "rarity_tier": rarity_tier,
            "unlock_cost": unlock_cost,
            "created_at_dt": created_at_dt,
            "preview_image_url": preview_image_url,
        }.items():
            setattr(cosmetic_items_edited_record, key, value)

        db.commit()

        db.refresh(cosmetic_items_edited_record)

        cosmetic_items_edited_record = (
            cosmetic_items_edited_record.to_dict()
            if hasattr(cosmetic_items_edited_record, "to_dict")
            else vars(cosmetic_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cosmetic_items_edited_record": cosmetic_items_edited_record},
    }
    return res


async def delete_cosmetic_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CosmeticItems)
    query = query.filter(and_(models.CosmeticItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cosmetic_items_deleted = record_to_delete.to_dict()
    else:
        cosmetic_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cosmetic_items_deleted": cosmetic_items_deleted},
    }
    return res


async def get_race_results(
    request: Request,
    db: Session,
):

    query = db.query(models.RaceResults)

    race_results_all = query.all()
    race_results_all = (
        [new_data.to_dict() for new_data in race_results_all]
        if race_results_all
        else race_results_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_results_all": race_results_all},
    }
    return res


async def get_car_customizations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CarCustomizations)
    query = query.filter(and_(models.CarCustomizations.id == id))

    car_customizations_one = query.first()

    car_customizations_one = (
        (
            car_customizations_one.to_dict()
            if hasattr(car_customizations_one, "to_dict")
            else vars(car_customizations_one)
        )
        if car_customizations_one
        else car_customizations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_customizations_one": car_customizations_one},
    }
    return res


async def post_car_customizations(
    request: Request,
    db: Session,
    raw_data: schemas.PostCarCustomizations,
):
    car_id: Union[int, float] = raw_data.car_id
    paint_finish: str = raw_data.paint_finish
    paint_color_hex: str = raw_data.paint_color_hex
    body_kit_id: Union[int, float] = raw_data.body_kit_id
    spoiler_id: Union[int, float] = raw_data.spoiler_id
    rim_id: Union[int, float] = raw_data.rim_id
    window_tint: str = raw_data.window_tint
    underglow_color: str = raw_data.underglow_color
    decal_id: Union[int, float] = raw_data.decal_id
    turbo_tier: Union[int, float] = raw_data.turbo_tier
    nitro_tier: Union[int, float] = raw_data.nitro_tier
    suspension_tier: Union[int, float] = raw_data.suspension_tier
    tire_tier: Union[int, float] = raw_data.tire_tier
    current_damage_level: Union[int, float] = raw_data.current_damage_level
    neon_underglow_active: Union[int, float] = raw_data.neon_underglow_active
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "car_id": car_id,
        "rim_id": rim_id,
        "decal_id": decal_id,
        "tire_tier": tire_tier,
        "nitro_tier": nitro_tier,
        "spoiler_id": spoiler_id,
        "turbo_tier": turbo_tier,
        "body_kit_id": body_kit_id,
        "window_tint": window_tint,
        "paint_finish": paint_finish,
        "updated_at_dt": updated_at_dt,
        "paint_color_hex": paint_color_hex,
        "suspension_tier": suspension_tier,
        "underglow_color": underglow_color,
        "current_damage_level": current_damage_level,
        "neon_underglow_active": neon_underglow_active,
    }
    new_car_customizations = models.CarCustomizations(**record_to_be_added)
    db.add(new_car_customizations)
    db.commit()
    db.refresh(new_car_customizations)
    car_customizations_inserted_record = new_car_customizations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "car_customizations_inserted_record": car_customizations_inserted_record
        },
    }
    return res


async def put_car_customizations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCarCustomizationsId,
):
    id: str = raw_data.id
    car_id: Union[int, float] = raw_data.car_id
    paint_finish: str = raw_data.paint_finish
    paint_color_hex: str = raw_data.paint_color_hex
    body_kit_id: Union[int, float] = raw_data.body_kit_id
    spoiler_id: Union[int, float] = raw_data.spoiler_id
    rim_id: Union[int, float] = raw_data.rim_id
    window_tint: str = raw_data.window_tint
    underglow_color: str = raw_data.underglow_color
    decal_id: Union[int, float] = raw_data.decal_id
    turbo_tier: Union[int, float] = raw_data.turbo_tier
    nitro_tier: Union[int, float] = raw_data.nitro_tier
    suspension_tier: Union[int, float] = raw_data.suspension_tier
    tire_tier: Union[int, float] = raw_data.tire_tier
    current_damage_level: Union[int, float] = raw_data.current_damage_level
    neon_underglow_active: Union[int, float] = raw_data.neon_underglow_active
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.CarCustomizations)
    query = query.filter(and_(models.CarCustomizations.id == id))
    car_customizations_edited_record = query.first()

    if car_customizations_edited_record:
        for key, value in {
            "id": id,
            "car_id": car_id,
            "rim_id": rim_id,
            "decal_id": decal_id,
            "tire_tier": tire_tier,
            "nitro_tier": nitro_tier,
            "spoiler_id": spoiler_id,
            "turbo_tier": turbo_tier,
            "body_kit_id": body_kit_id,
            "window_tint": window_tint,
            "paint_finish": paint_finish,
            "updated_at_dt": updated_at_dt,
            "paint_color_hex": paint_color_hex,
            "suspension_tier": suspension_tier,
            "underglow_color": underglow_color,
            "current_damage_level": current_damage_level,
            "neon_underglow_active": neon_underglow_active,
        }.items():
            setattr(car_customizations_edited_record, key, value)

        db.commit()

        db.refresh(car_customizations_edited_record)

        car_customizations_edited_record = (
            car_customizations_edited_record.to_dict()
            if hasattr(car_customizations_edited_record, "to_dict")
            else vars(car_customizations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_customizations_edited_record": car_customizations_edited_record},
    }
    return res


async def delete_car_customizations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CarCustomizations)
    query = query.filter(and_(models.CarCustomizations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        car_customizations_deleted = record_to_delete.to_dict()
    else:
        car_customizations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"car_customizations_deleted": car_customizations_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_race_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceSessions)
    query = query.filter(and_(models.RaceSessions.id == id))

    race_sessions_one = query.first()

    race_sessions_one = (
        (
            race_sessions_one.to_dict()
            if hasattr(race_sessions_one, "to_dict")
            else vars(race_sessions_one)
        )
        if race_sessions_one
        else race_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_sessions_one": race_sessions_one},
    }
    return res


async def post_race_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostRaceSessions,
):
    map_id: Union[int, float] = raw_data.map_id
    race_mode_id: Union[int, float] = raw_data.race_mode_id
    session_status: str = raw_data.session_status
    weather_override: str = raw_data.weather_override
    total_laps: Union[int, float] = raw_data.total_laps
    is_multiplayer: Union[int, float] = raw_data.is_multiplayer
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    ended_at_dt: str = convert_to_datetime(raw_data.ended_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "map_id": map_id,
        "total_laps": total_laps,
        "ended_at_dt": ended_at_dt,
        "race_mode_id": race_mode_id,
        "created_at_dt": created_at_dt,
        "started_at_dt": started_at_dt,
        "is_multiplayer": is_multiplayer,
        "session_status": session_status,
        "weather_override": weather_override,
    }
    new_race_sessions = models.RaceSessions(**record_to_be_added)
    db.add(new_race_sessions)
    db.commit()
    db.refresh(new_race_sessions)
    race_sessions_inserted_record = new_race_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_sessions_inserted_record": race_sessions_inserted_record},
    }
    return res


async def put_race_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRaceSessionsId,
):
    id: str = raw_data.id
    map_id: Union[int, float] = raw_data.map_id
    race_mode_id: Union[int, float] = raw_data.race_mode_id
    session_status: str = raw_data.session_status
    weather_override: str = raw_data.weather_override
    total_laps: Union[int, float] = raw_data.total_laps
    is_multiplayer: Union[int, float] = raw_data.is_multiplayer
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    ended_at_dt: str = convert_to_datetime(raw_data.ended_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RaceSessions)
    query = query.filter(and_(models.RaceSessions.id == id))
    race_sessions_edited_record = query.first()

    if race_sessions_edited_record:
        for key, value in {
            "id": id,
            "map_id": map_id,
            "total_laps": total_laps,
            "ended_at_dt": ended_at_dt,
            "race_mode_id": race_mode_id,
            "created_at_dt": created_at_dt,
            "started_at_dt": started_at_dt,
            "is_multiplayer": is_multiplayer,
            "session_status": session_status,
            "weather_override": weather_override,
        }.items():
            setattr(race_sessions_edited_record, key, value)

        db.commit()

        db.refresh(race_sessions_edited_record)

        race_sessions_edited_record = (
            race_sessions_edited_record.to_dict()
            if hasattr(race_sessions_edited_record, "to_dict")
            else vars(race_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_sessions_edited_record": race_sessions_edited_record},
    }
    return res


async def delete_race_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceSessions)
    query = query.filter(and_(models.RaceSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        race_sessions_deleted = record_to_delete.to_dict()
    else:
        race_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_sessions_deleted": race_sessions_deleted},
    }
    return res


async def get_rank_season_rewards_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RankSeasonRewards)
    query = query.filter(and_(models.RankSeasonRewards.id == id))

    rank_season_rewards_one = query.first()

    rank_season_rewards_one = (
        (
            rank_season_rewards_one.to_dict()
            if hasattr(rank_season_rewards_one, "to_dict")
            else vars(rank_season_rewards_one)
        )
        if rank_season_rewards_one
        else rank_season_rewards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_season_rewards_one": rank_season_rewards_one},
    }
    return res


async def post_rank_season_rewards(
    request: Request,
    db: Session,
    raw_data: schemas.PostRankSeasonRewards,
):
    season_id: Union[int, float] = raw_data.season_id
    rank_tier: str = raw_data.rank_tier
    reward_type: str = raw_data.reward_type
    reward_value: Union[int, float] = raw_data.reward_value
    reward_description: str = raw_data.reward_description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rank_tier": rank_tier,
        "season_id": season_id,
        "reward_type": reward_type,
        "reward_value": reward_value,
        "created_at_dt": created_at_dt,
        "reward_description": reward_description,
    }
    new_rank_season_rewards = models.RankSeasonRewards(**record_to_be_added)
    db.add(new_rank_season_rewards)
    db.commit()
    db.refresh(new_rank_season_rewards)
    rank_season_rewards_inserted_record = new_rank_season_rewards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "rank_season_rewards_inserted_record": rank_season_rewards_inserted_record
        },
    }
    return res


async def put_rank_season_rewards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRankSeasonRewardsId,
):
    id: str = raw_data.id
    season_id: Union[int, float] = raw_data.season_id
    rank_tier: str = raw_data.rank_tier
    reward_type: str = raw_data.reward_type
    reward_value: Union[int, float] = raw_data.reward_value
    reward_description: str = raw_data.reward_description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RankSeasonRewards)
    query = query.filter(and_(models.RankSeasonRewards.id == id))
    rank_season_rewards_edited_record = query.first()

    if rank_season_rewards_edited_record:
        for key, value in {
            "id": id,
            "rank_tier": rank_tier,
            "season_id": season_id,
            "reward_type": reward_type,
            "reward_value": reward_value,
            "created_at_dt": created_at_dt,
            "reward_description": reward_description,
        }.items():
            setattr(rank_season_rewards_edited_record, key, value)

        db.commit()

        db.refresh(rank_season_rewards_edited_record)

        rank_season_rewards_edited_record = (
            rank_season_rewards_edited_record.to_dict()
            if hasattr(rank_season_rewards_edited_record, "to_dict")
            else vars(rank_season_rewards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "rank_season_rewards_edited_record": rank_season_rewards_edited_record
        },
    }
    return res


async def delete_rank_season_rewards_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RankSeasonRewards)
    query = query.filter(and_(models.RankSeasonRewards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rank_season_rewards_deleted = record_to_delete.to_dict()
    else:
        rank_season_rewards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_season_rewards_deleted": rank_season_rewards_deleted},
    }
    return res


async def get_repair_shops_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RepairShops)
    query = query.filter(and_(models.RepairShops.id == id))

    repair_shops_one = query.first()

    repair_shops_one = (
        (
            repair_shops_one.to_dict()
            if hasattr(repair_shops_one, "to_dict")
            else vars(repair_shops_one)
        )
        if repair_shops_one
        else repair_shops_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_shops_one": repair_shops_one},
    }
    return res


async def post_repair_shops(
    request: Request,
    db: Session,
    raw_data: schemas.PostRepairShops,
):
    shop_name: str = raw_data.shop_name
    map_id: Union[int, float] = raw_data.map_id
    repair_cost_per_unit: Union[int, float] = raw_data.repair_cost_per_unit
    fuel_cost_per_unit: Union[int, float] = raw_data.fuel_cost_per_unit
    world_x_position: float = raw_data.world_x_position
    world_y_position: float = raw_data.world_y_position
    world_z_position: float = raw_data.world_z_position
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "map_id": map_id,
        "is_active": is_active,
        "shop_name": shop_name,
        "created_at_dt": created_at_dt,
        "world_x_position": world_x_position,
        "world_y_position": world_y_position,
        "world_z_position": world_z_position,
        "fuel_cost_per_unit": fuel_cost_per_unit,
        "repair_cost_per_unit": repair_cost_per_unit,
    }
    new_repair_shops = models.RepairShops(**record_to_be_added)
    db.add(new_repair_shops)
    db.commit()
    db.refresh(new_repair_shops)
    repair_shops_inserted_record = new_repair_shops.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_shops_inserted_record": repair_shops_inserted_record},
    }
    return res


async def put_repair_shops_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRepairShopsId,
):
    id: str = raw_data.id
    shop_name: str = raw_data.shop_name
    map_id: Union[int, float] = raw_data.map_id
    repair_cost_per_unit: Union[int, float] = raw_data.repair_cost_per_unit
    fuel_cost_per_unit: Union[int, float] = raw_data.fuel_cost_per_unit
    world_x_position: float = raw_data.world_x_position
    world_y_position: float = raw_data.world_y_position
    world_z_position: float = raw_data.world_z_position
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RepairShops)
    query = query.filter(and_(models.RepairShops.id == id))
    repair_shops_edited_record = query.first()

    if repair_shops_edited_record:
        for key, value in {
            "id": id,
            "map_id": map_id,
            "is_active": is_active,
            "shop_name": shop_name,
            "created_at_dt": created_at_dt,
            "world_x_position": world_x_position,
            "world_y_position": world_y_position,
            "world_z_position": world_z_position,
            "fuel_cost_per_unit": fuel_cost_per_unit,
            "repair_cost_per_unit": repair_cost_per_unit,
        }.items():
            setattr(repair_shops_edited_record, key, value)

        db.commit()

        db.refresh(repair_shops_edited_record)

        repair_shops_edited_record = (
            repair_shops_edited_record.to_dict()
            if hasattr(repair_shops_edited_record, "to_dict")
            else vars(repair_shops_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_shops_edited_record": repair_shops_edited_record},
    }
    return res


async def delete_repair_shops_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RepairShops)
    query = query.filter(and_(models.RepairShops.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        repair_shops_deleted = record_to_delete.to_dict()
    else:
        repair_shops_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"repair_shops_deleted": repair_shops_deleted},
    }
    return res


async def get_race_modes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceModes)
    query = query.filter(and_(models.RaceModes.id == id))

    race_modes_one = query.first()

    race_modes_one = (
        (
            race_modes_one.to_dict()
            if hasattr(race_modes_one, "to_dict")
            else vars(race_modes_one)
        )
        if race_modes_one
        else race_modes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_modes_one": race_modes_one},
    }
    return res


async def post_race_modes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRaceModes,
):
    mode_key: str = raw_data.mode_key
    display_name: str = raw_data.display_name
    description: str = raw_data.description
    entry_fee: Union[int, float] = raw_data.entry_fee
    xp_multiplier: float = raw_data.xp_multiplier
    currency_multiplier: float = raw_data.currency_multiplier
    min_players: Union[int, float] = raw_data.min_players
    max_players: Union[int, float] = raw_data.max_players
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "mode_key": mode_key,
        "entry_fee": entry_fee,
        "is_active": is_active,
        "description": description,
        "max_players": max_players,
        "min_players": min_players,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "xp_multiplier": xp_multiplier,
        "currency_multiplier": currency_multiplier,
    }
    new_race_modes = models.RaceModes(**record_to_be_added)
    db.add(new_race_modes)
    db.commit()
    db.refresh(new_race_modes)
    race_modes_inserted_record = new_race_modes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_modes_inserted_record": race_modes_inserted_record},
    }
    return res


async def put_race_modes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRaceModesId,
):
    id: str = raw_data.id
    mode_key: str = raw_data.mode_key
    display_name: str = raw_data.display_name
    description: str = raw_data.description
    entry_fee: Union[int, float] = raw_data.entry_fee
    xp_multiplier: float = raw_data.xp_multiplier
    currency_multiplier: float = raw_data.currency_multiplier
    min_players: Union[int, float] = raw_data.min_players
    max_players: Union[int, float] = raw_data.max_players
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RaceModes)
    query = query.filter(and_(models.RaceModes.id == id))
    race_modes_edited_record = query.first()

    if race_modes_edited_record:
        for key, value in {
            "id": id,
            "mode_key": mode_key,
            "entry_fee": entry_fee,
            "is_active": is_active,
            "description": description,
            "max_players": max_players,
            "min_players": min_players,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "xp_multiplier": xp_multiplier,
            "currency_multiplier": currency_multiplier,
        }.items():
            setattr(race_modes_edited_record, key, value)

        db.commit()

        db.refresh(race_modes_edited_record)

        race_modes_edited_record = (
            race_modes_edited_record.to_dict()
            if hasattr(race_modes_edited_record, "to_dict")
            else vars(race_modes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_modes_edited_record": race_modes_edited_record},
    }
    return res


async def delete_race_modes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceModes)
    query = query.filter(and_(models.RaceModes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        race_modes_deleted = record_to_delete.to_dict()
    else:
        race_modes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_modes_deleted": race_modes_deleted},
    }
    return res


async def get_race_results_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceResults)
    query = query.filter(and_(models.RaceResults.id == id))

    race_results_one = query.first()

    race_results_one = (
        (
            race_results_one.to_dict()
            if hasattr(race_results_one, "to_dict")
            else vars(race_results_one)
        )
        if race_results_one
        else race_results_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_results_one": race_results_one},
    }
    return res


async def post_race_results(
    request: Request,
    db: Session,
    raw_data: schemas.PostRaceResults,
):
    user_id: Union[int, float] = raw_data.user_id
    character_id: Union[int, float] = raw_data.character_id
    map_name: str = raw_data.map_name
    finish_position: Union[int, float] = raw_data.finish_position
    lap_time_ms: Union[int, float] = raw_data.lap_time_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "map_name": map_name,
        "lap_time_ms": lap_time_ms,
        "character_id": character_id,
        "created_at_dt": created_at_dt,
        "finish_position": finish_position,
    }
    new_race_results = models.RaceResults(**record_to_be_added)
    db.add(new_race_results)
    db.commit()
    db.refresh(new_race_results)
    race_results_inserted_record = new_race_results.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_results_inserted_record": race_results_inserted_record},
    }
    return res


async def put_race_results_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRaceResultsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    character_id: Union[int, float] = raw_data.character_id
    map_name: str = raw_data.map_name
    finish_position: Union[int, float] = raw_data.finish_position
    lap_time_ms: Union[int, float] = raw_data.lap_time_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RaceResults)
    query = query.filter(and_(models.RaceResults.id == id))
    race_results_edited_record = query.first()

    if race_results_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "map_name": map_name,
            "lap_time_ms": lap_time_ms,
            "character_id": character_id,
            "created_at_dt": created_at_dt,
            "finish_position": finish_position,
        }.items():
            setattr(race_results_edited_record, key, value)

        db.commit()

        db.refresh(race_results_edited_record)

        race_results_edited_record = (
            race_results_edited_record.to_dict()
            if hasattr(race_results_edited_record, "to_dict")
            else vars(race_results_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_results_edited_record": race_results_edited_record},
    }
    return res


async def delete_race_results_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceResults)
    query = query.filter(and_(models.RaceResults.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        race_results_deleted = record_to_delete.to_dict()
    else:
        race_results_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_results_deleted": race_results_deleted},
    }
    return res


async def get_rank_seasons_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RankSeasons)
    query = query.filter(and_(models.RankSeasons.id == id))

    rank_seasons_one = query.first()

    rank_seasons_one = (
        (
            rank_seasons_one.to_dict()
            if hasattr(rank_seasons_one, "to_dict")
            else vars(rank_seasons_one)
        )
        if rank_seasons_one
        else rank_seasons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_seasons_one": rank_seasons_one},
    }
    return res


async def post_rank_seasons(
    request: Request,
    db: Session,
    raw_data: schemas.PostRankSeasons,
):
    season_name: str = raw_data.season_name
    season_number: Union[int, float] = raw_data.season_number
    starts_at_dt: str = convert_to_datetime(raw_data.starts_at_dt)
    ends_at_dt: str = convert_to_datetime(raw_data.ends_at_dt)
    is_active: Union[int, float] = raw_data.is_active
    reward_description: str = raw_data.reward_description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "ends_at_dt": ends_at_dt,
        "season_name": season_name,
        "starts_at_dt": starts_at_dt,
        "created_at_dt": created_at_dt,
        "season_number": season_number,
        "reward_description": reward_description,
    }
    new_rank_seasons = models.RankSeasons(**record_to_be_added)
    db.add(new_rank_seasons)
    db.commit()
    db.refresh(new_rank_seasons)
    rank_seasons_inserted_record = new_rank_seasons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_seasons_inserted_record": rank_seasons_inserted_record},
    }
    return res


async def put_rank_seasons_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRankSeasonsId,
):
    id: str = raw_data.id
    season_name: str = raw_data.season_name
    season_number: Union[int, float] = raw_data.season_number
    starts_at_dt: str = convert_to_datetime(raw_data.starts_at_dt)
    ends_at_dt: str = convert_to_datetime(raw_data.ends_at_dt)
    is_active: Union[int, float] = raw_data.is_active
    reward_description: str = raw_data.reward_description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RankSeasons)
    query = query.filter(and_(models.RankSeasons.id == id))
    rank_seasons_edited_record = query.first()

    if rank_seasons_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "ends_at_dt": ends_at_dt,
            "season_name": season_name,
            "starts_at_dt": starts_at_dt,
            "created_at_dt": created_at_dt,
            "season_number": season_number,
            "reward_description": reward_description,
        }.items():
            setattr(rank_seasons_edited_record, key, value)

        db.commit()

        db.refresh(rank_seasons_edited_record)

        rank_seasons_edited_record = (
            rank_seasons_edited_record.to_dict()
            if hasattr(rank_seasons_edited_record, "to_dict")
            else vars(rank_seasons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_seasons_edited_record": rank_seasons_edited_record},
    }
    return res


async def delete_rank_seasons_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RankSeasons)
    query = query.filter(and_(models.RankSeasons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rank_seasons_deleted = record_to_delete.to_dict()
    else:
        rank_seasons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rank_seasons_deleted": rank_seasons_deleted},
    }
    return res


async def get_story_missions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.StoryMissions)
    query = query.filter(and_(models.StoryMissions.id == id))

    story_missions_one = query.first()

    story_missions_one = (
        (
            story_missions_one.to_dict()
            if hasattr(story_missions_one, "to_dict")
            else vars(story_missions_one)
        )
        if story_missions_one
        else story_missions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_missions_one": story_missions_one},
    }
    return res


async def post_story_missions(
    request: Request,
    db: Session,
    raw_data: schemas.PostStoryMissions,
):
    mission_title: str = raw_data.mission_title
    mission_description: str = raw_data.mission_description
    map_id: Union[int, float] = raw_data.map_id
    sequence_order: Union[int, float] = raw_data.sequence_order
    xp_reward: Union[int, float] = raw_data.xp_reward
    currency_reward: Union[int, float] = raw_data.currency_reward
    unlock_condition: str = raw_data.unlock_condition
    cutscene_url: str = raw_data.cutscene_url
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "map_id": map_id,
        "is_active": is_active,
        "xp_reward": xp_reward,
        "cutscene_url": cutscene_url,
        "created_at_dt": created_at_dt,
        "mission_title": mission_title,
        "sequence_order": sequence_order,
        "currency_reward": currency_reward,
        "unlock_condition": unlock_condition,
        "mission_description": mission_description,
    }
    new_story_missions = models.StoryMissions(**record_to_be_added)
    db.add(new_story_missions)
    db.commit()
    db.refresh(new_story_missions)
    story_missions_inserted_record = new_story_missions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_missions_inserted_record": story_missions_inserted_record},
    }
    return res


async def put_story_missions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStoryMissionsId,
):
    id: str = raw_data.id
    mission_title: str = raw_data.mission_title
    mission_description: str = raw_data.mission_description
    map_id: Union[int, float] = raw_data.map_id
    sequence_order: Union[int, float] = raw_data.sequence_order
    xp_reward: Union[int, float] = raw_data.xp_reward
    currency_reward: Union[int, float] = raw_data.currency_reward
    unlock_condition: str = raw_data.unlock_condition
    cutscene_url: str = raw_data.cutscene_url
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StoryMissions)
    query = query.filter(and_(models.StoryMissions.id == id))
    story_missions_edited_record = query.first()

    if story_missions_edited_record:
        for key, value in {
            "id": id,
            "map_id": map_id,
            "is_active": is_active,
            "xp_reward": xp_reward,
            "cutscene_url": cutscene_url,
            "created_at_dt": created_at_dt,
            "mission_title": mission_title,
            "sequence_order": sequence_order,
            "currency_reward": currency_reward,
            "unlock_condition": unlock_condition,
            "mission_description": mission_description,
        }.items():
            setattr(story_missions_edited_record, key, value)

        db.commit()

        db.refresh(story_missions_edited_record)

        story_missions_edited_record = (
            story_missions_edited_record.to_dict()
            if hasattr(story_missions_edited_record, "to_dict")
            else vars(story_missions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_missions_edited_record": story_missions_edited_record},
    }
    return res


async def delete_story_missions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.StoryMissions)
    query = query.filter(and_(models.StoryMissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        story_missions_deleted = record_to_delete.to_dict()
    else:
        story_missions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_missions_deleted": story_missions_deleted},
    }
    return res


async def get_race_session_results_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceSessionResults)
    query = query.filter(and_(models.RaceSessionResults.id == id))

    race_session_results_one = query.first()

    race_session_results_one = (
        (
            race_session_results_one.to_dict()
            if hasattr(race_session_results_one, "to_dict")
            else vars(race_session_results_one)
        )
        if race_session_results_one
        else race_session_results_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_session_results_one": race_session_results_one},
    }
    return res


async def post_race_session_results(
    request: Request,
    db: Session,
    raw_data: schemas.PostRaceSessionResults,
):
    session_id: Union[int, float] = raw_data.session_id
    user_id: Union[int, float] = raw_data.user_id
    car_id: Union[int, float] = raw_data.car_id
    character_id: Union[int, float] = raw_data.character_id
    finish_position: Union[int, float] = raw_data.finish_position
    lap_time_ms: Union[int, float] = raw_data.lap_time_ms
    total_race_time_ms: Union[int, float] = raw_data.total_race_time_ms
    drift_score: Union[int, float] = raw_data.drift_score
    police_escaped: Union[int, float] = raw_data.police_escaped
    police_stars_reached: Union[int, float] = raw_data.police_stars_reached
    nitro_used_count: Union[int, float] = raw_data.nitro_used_count
    xp_earned: Union[int, float] = raw_data.xp_earned
    currency_earned: Union[int, float] = raw_data.currency_earned
    dnf: Union[int, float] = raw_data.dnf
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "dnf": dnf,
        "car_id": car_id,
        "user_id": user_id,
        "xp_earned": xp_earned,
        "session_id": session_id,
        "drift_score": drift_score,
        "lap_time_ms": lap_time_ms,
        "character_id": character_id,
        "created_at_dt": created_at_dt,
        "police_escaped": police_escaped,
        "currency_earned": currency_earned,
        "finish_position": finish_position,
        "nitro_used_count": nitro_used_count,
        "total_race_time_ms": total_race_time_ms,
        "police_stars_reached": police_stars_reached,
    }
    new_race_session_results = models.RaceSessionResults(**record_to_be_added)
    db.add(new_race_session_results)
    db.commit()
    db.refresh(new_race_session_results)
    race_session_results_inserted_record = new_race_session_results.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "race_session_results_inserted_record": race_session_results_inserted_record
        },
    }
    return res


async def put_race_session_results_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRaceSessionResultsId,
):
    id: str = raw_data.id
    session_id: Union[int, float] = raw_data.session_id
    user_id: Union[int, float] = raw_data.user_id
    car_id: Union[int, float] = raw_data.car_id
    character_id: Union[int, float] = raw_data.character_id
    finish_position: Union[int, float] = raw_data.finish_position
    lap_time_ms: Union[int, float] = raw_data.lap_time_ms
    total_race_time_ms: Union[int, float] = raw_data.total_race_time_ms
    drift_score: Union[int, float] = raw_data.drift_score
    police_escaped: Union[int, float] = raw_data.police_escaped
    police_stars_reached: Union[int, float] = raw_data.police_stars_reached
    nitro_used_count: Union[int, float] = raw_data.nitro_used_count
    xp_earned: Union[int, float] = raw_data.xp_earned
    currency_earned: Union[int, float] = raw_data.currency_earned
    dnf: Union[int, float] = raw_data.dnf
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.RaceSessionResults)
    query = query.filter(and_(models.RaceSessionResults.id == id))
    race_session_results_edited_record = query.first()

    if race_session_results_edited_record:
        for key, value in {
            "id": id,
            "dnf": dnf,
            "car_id": car_id,
            "user_id": user_id,
            "xp_earned": xp_earned,
            "session_id": session_id,
            "drift_score": drift_score,
            "lap_time_ms": lap_time_ms,
            "character_id": character_id,
            "created_at_dt": created_at_dt,
            "police_escaped": police_escaped,
            "currency_earned": currency_earned,
            "finish_position": finish_position,
            "nitro_used_count": nitro_used_count,
            "total_race_time_ms": total_race_time_ms,
            "police_stars_reached": police_stars_reached,
        }.items():
            setattr(race_session_results_edited_record, key, value)

        db.commit()

        db.refresh(race_session_results_edited_record)

        race_session_results_edited_record = (
            race_session_results_edited_record.to_dict()
            if hasattr(race_session_results_edited_record, "to_dict")
            else vars(race_session_results_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "race_session_results_edited_record": race_session_results_edited_record
        },
    }
    return res


async def delete_race_session_results_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.RaceSessionResults)
    query = query.filter(and_(models.RaceSessionResults.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        race_session_results_deleted = record_to_delete.to_dict()
    else:
        race_session_results_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"race_session_results_deleted": race_session_results_deleted},
    }
    return res
