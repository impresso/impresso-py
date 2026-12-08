from typing import Any, Dict, Type, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ContentItemUserAccessRights")


@_attrs_define
class ContentItemUserAccessRights:
    """Effective access rights of the currently authenticated user for a content item.

    Attributes:
        explore (bool): Whether the current user can explore this content item (metadata and search results context) in
            the web application.
        get_transcript (bool): Whether the current user can download the transcript (title and content) of this content
            item.
        get_images (bool): Whether the current user can download the images (facsimile, IIIF thumbnails and regions) of
            this content item.
    """

    explore: bool
    get_transcript: bool
    get_images: bool

    def to_dict(self) -> Dict[str, Any]:
        explore = self.explore

        get_transcript = self.get_transcript

        get_images = self.get_images

        field_dict: Dict[str, Any] = {}
        field_dict.update(
            {
                "explore": explore,
                "getTranscript": get_transcript,
                "getImages": get_images,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        explore = d.pop("explore")

        get_transcript = d.pop("getTranscript")

        get_images = d.pop("getImages")

        content_item_user_access_rights = cls(
            explore=explore,
            get_transcript=get_transcript,
            get_images=get_images,
        )

        return content_item_user_access_rights
