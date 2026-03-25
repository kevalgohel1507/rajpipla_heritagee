from django.core.management.base import BaseCommand
from django.utils import timezone
from heritage.models import (
    PalaceInfo, HistoricalEvent, Gallery, TouristInfo, 
    VirtualTour, Event
)
from django.core.files import File
import os
from django.conf import settings


class Command(BaseCommand):
    help = 'Load initial data for Rajpipla Palace website'
    
    def handle(self, *args, **options):
        # Create PalaceInfo
        palace, created = PalaceInfo.objects.get_or_create(
            title="Rajpipla Palace",
            defaults={
                "description": """
                    <p>Rajpipla Palace is a magnificent heritage site located in the Narmada district of Gujarat, India. Built in the early 20th century, this architectural marvel stands as a testament to the grandeur of the Rajpipla state.</p>
                    <p>The palace showcases a unique blend of architectural styles, combining elements of Indian and European design. Its imposing structure, intricate carvings, and sprawling gardens make it one of the most significant cultural landmarks in the region.</p>
                    <p>Originally the residence of the Maharajas of Rajpipla, the palace has witnessed centuries of history and played a pivotal role in the cultural and political landscape of the region. Today, it stands as a symbol of the rich heritage and royal legacy of Rajpipla.</p>
                """,
                "established_year": 1910,
                "architectural_style": "Indo-Saracenic",
                "current_status": "Museum & Heritage Site",
                "slug": "rajpipla-palace"
            }
        )
        
        if created:
            # Set a default image for the palace
            image_path = os.path.join(settings.BASE_DIR, 'static/images/palace-default.jpg')
            if os.path.exists(image_path):
                with open(image_path, 'rb') as f:
                    palace.main_image.save('palace-default.jpg', File(f), save=True)
            
            self.stdout.write(self.style.SUCCESS('Successfully created PalaceInfo'))
        else:
            self.stdout.write(self.style.WARNING('PalaceInfo already exists'))
        
        # Create Historical Events
        events_data = [
            {
                "title": "Foundation of Rajpipla State",
                "description": """
                    <p>The Rajpipla State was founded in the 14th century by Rana Shri Harpalji. The region has a rich history dating back to ancient times, with mentions in various historical texts and scriptures.</p>
                    <p>The early rulers of Rajpipla were known for their bravery and administrative skills, establishing a strong foundation for the princely state that would flourish for centuries.</p>
                """,
                "event_date": timezone.datetime(1340, 1, 1).date(),
                "palace": palace,
                "slug": "foundation-of-rajpipla-state"
            },
            {
                "title": "Construction of the Palace",
                "description": """
                    <p>The current Rajpipla Palace was commissioned by Maharana Chhatrasinhji in the early 20th century. The construction was a monumental undertaking that spanned several years and involved artisans and craftsmen from across India and abroad.</p>
                    <p>The palace was designed to showcase the prosperity and cultural sophistication of the Rajpipla state, featuring the finest materials and architectural elements of the time.</p>
                """,
                "event_date": timezone.datetime(1910, 1, 1).date(),
                "palace": palace,
                "slug": "construction-of-the-palace"
            },
            {
                "title": "Integration with India",
                "description": """
                    <p>Following India's independence in 1947, the Rajpipla State, like other princely states, was integrated into the Indian Union. This marked a significant transition in the palace's history, as it transformed from a seat of power to a symbol of cultural heritage.</p>
                    <p>The Maharaja of Rajpipla played a crucial role in ensuring a smooth transition during this period of political change.</p>
                """,
                "event_date": timezone.datetime(1948, 6, 10).date(),
                "palace": palace,
                "slug": "integration-with-india"
            },
            {
                "title": "Palace Opens to Public",
                "description": """
                    <p>In a landmark decision, the royal family opened the Rajpipla Palace to the public, transforming it into a museum and heritage site. This move allowed visitors from around the world to experience the grandeur of the palace and learn about the rich history of Rajpipla.</p>
                    <p>The palace now serves as a cultural center, hosting various events, exhibitions, and educational programs that celebrate the heritage of the region.</p>
                """,
                "event_date": timezone.datetime(1995, 3, 15).date(),
                "palace": palace,
                "slug": "palace-opens-to-public"
            }
        ]
        
        for event_data in events_data:
            event, created = HistoricalEvent.objects.get_or_create(
                title=event_data["title"],
                defaults=event_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created Historical Event: {event.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Historical Event already exists: {event.title}'))
        
        # Create Gallery Images
        gallery_data = [
            {"title": "Palace Exterior", "description": "A stunning view of the palace exterior showcasing its magnificent architecture.", "featured": True},
            {"title": "Grand Durbar Hall", "description": "The opulent Durbar Hall where the Maharaja held court and entertained guests.", "featured": True},
            {"title": "Royal Gardens", "description": "The beautifully manicured gardens surrounding the palace.", "featured": False},
            {"title": "Throne Room", "description": "The ornate throne room with its intricate decorations and royal artifacts.", "featured": True},
            {"title": "Palace at Sunset", "description": "A breathtaking view of the palace bathed in the golden light of sunset.", "featured": False},
            {"title": "Vintage Car Collection", "description": "The impressive collection of vintage cars owned by the royal family.", "featured": False},
        ]
        
        for gallery_item in gallery_data:
            image, created = Gallery.objects.get_or_create(
                title=gallery_item["title"],
                defaults={
                    "description": gallery_item["description"],
                    "palace": palace,
                    "featured": gallery_item["featured"]
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created Gallery Image: {image.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Gallery Image already exists: {image.title}'))
        
        # Create Tourist Info
        tourist_info_data = [
            {
                "title": "Location & Directions",
                "category": "location",
                "description": """
                    <p><strong>Address:</strong> Rajpipla Palace, Narmada District, Gujarat, India</p>
                    <p><strong>How to Reach:</strong></p>
                    <ul>
                        <li><strong>By Air:</strong> The nearest airport is Vadodara (120 km). From there, you can hire a taxi or take a bus to Rajpipla.</li>
                        <li><strong>By Rail:</strong> The nearest railway station is Ankleshwar (60 km). Taxis and buses are available from the station to Rajpipla.</li>
                        <li><strong>By Road:</strong> Rajpipla is well-connected by road to major cities in Gujarat. State transport buses and private taxis are available.</li>
                    </ul>
                """,
                "palace": palace,
                "slug": "location-directions"
            },
            {
                "title": "Timings & Tickets",
                "category": "timing",
                "description": """
                    <p><strong>Opening Hours:</strong></p>
                    <ul>
                        <li>Tuesday to Sunday: 9:30 AM to 5:30 PM</li>
                        <li>Monday: Closed</li>
                    </ul>
                    <p><strong>Ticket Prices:</strong></p>
                    <ul>
                        <li>Indian Adults: ₹50</li>
                        <li>Indian Children (5-12 years): ₹25</li>
                        <li>Foreign Adults: ₹200</li>
                        <li>Foreign Children: ₹100</li>
                        <li>Camera Fee: ₹50</li>
                        <li>Video Camera Fee: ₹100</li>
                    </ul>
                    <p><strong>Note:</strong> Tickets can be purchased at the palace entrance. Online booking facility is also available.</p>
                """,
                "palace": palace,
                "slug": "timings-tickets"
            },
            {
                "title": "Nearby Attractions",
                "category": "attraction",
                "description": """
                    <p>While visiting Rajpipla Palace, you can also explore these nearby attractions:</p>
                    <ul>
                        <li><strong>Sardar Sarovar Dam:</strong> One of the largest dams in the world, offering breathtaking views of the Narmada River.</li>
                        <li><strong>Statue of Unity:</strong> The world's tallest statue, located approximately 90 km from Rajpipla.</li>
                        <li><strong>Narmada Park:</strong> A beautiful park along the banks of the Narmada River, perfect for picnics and leisurely walks.</li>
                        <li><strong>Shoolpaneshwar Wildlife Sanctuary:</strong> A haven for nature lovers, home to diverse flora and fauna.</li>
                        <li><strong>Zarwani Waterfall:</strong> A picturesque waterfall located in the midst of lush green forests.</li>
                    </ul>
                """,
                "palace": palace,
                "slug": "nearby-attractions"
            },
            {
                "title": "Accommodation Options",
                "category": "accommodation",
                "description": """
                    <p>For visitors planning to stay overnight, there are several accommodation options in and around Rajpipla:</p>
                    <ul>
                        <li><strong>Heritage Hotels:</strong> Experience royal hospitality at heritage hotels that have been converted from historic buildings.</li>
                        <li><strong>Government Guest Houses:</strong> The Gujarat Tourism Department operates guest houses that offer comfortable stay options at reasonable rates.</li>
                        <li><strong>Private Hotels & Resorts:</strong> Several private hotels and resorts are available in Rajpipla and nearby areas, catering to different budgets.</li>
                        <li><strong>Homestays:</strong> For a more authentic experience, consider staying with local families who offer homestay accommodations.</li>
                    </ul>
                    <p><strong>Note:</strong> It is advisable to book accommodation in advance, especially during peak tourist seasons.</p>
                """,
                "palace": palace,
                "slug": "accommodation-options"
            },
            {
                "title": "Dining Options",
                "category": "dining",
                "description": """
                    <p>Rajpipla offers a variety of dining options that cater to different tastes and budgets:</p>
                    <ul>
                        <li><strong>Palace Restaurant:</strong> The in-house restaurant at Rajpipla Palace serves authentic Gujarati cuisine along with other Indian and international dishes.</li>
                        <li><strong>Local Eateries:</strong> Experience local flavors at small eateries and street food stalls in Rajpipla town.</li>
                        <li><strong>Multi-cuisine Restaurants:</strong> Several restaurants in the area offer a variety of cuisines including Indian, Chinese, and Continental.</li>
                        <li><strong>Traditional Thali:</strong> Don't miss the opportunity to savor a traditional Gujarati thali, a platter with a variety of dishes.</li>
                    </ul>
                    <p><strong>Special Note:</strong> Gujarati cuisine is predominantly vegetarian. If you have specific dietary requirements, it's advisable to check with the restaurant in advance.</p>
                """,
                "palace": palace,
                "slug": "dining-options"
            }
        ]
        
        for info_data in tourist_info_data:
            info, created = TouristInfo.objects.get_or_create(
                title=info_data["title"],
                defaults=info_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created Tourist Info: {info.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Tourist Info already exists: {info.title}'))
        
        # Create Virtual Tours
        virtual_tour_data = [
            {
                "title": "Palace Exterior 360° View",
                "description": "Experience a panoramic 360° view of the magnificent Rajpipla Palace exterior. Navigate around the palace to appreciate its architectural grandeur from every angle.",
                "tour_type": "360",
                "file_url": "https://example.com/360-palace-exterior",
                "palace": palace
            },
            {
                "title": "Durbar Hall Virtual Tour",
                "description": "Step into the opulent Durbar Hall with this immersive virtual tour. Explore the intricate details of the hall where the Maharaja held court and hosted royal gatherings.",
                "tour_type": "360",
                "file_url": "https://example.com/360-durbar-hall",
                "palace": palace
            },
            {
                "title": "Palace 3D Model",
                "description": "Explore a detailed 3D model of Rajpipla Palace. Rotate, zoom, and examine the architectural elements of this magnificent structure in this interactive experience.",
                "tour_type": "3d",
                "palace": palace
            },
            {
                "title": "Royal Heritage Video Tour",
                "description": "Join our expert guide on a comprehensive video tour of Rajpipla Palace. Learn about the history, architecture, and royal legacy as you explore the palace through this immersive video experience.",
                "tour_type": "video",
                "file_url": "https://example.com/video-royal-heritage-tour",
                "palace": palace
            }
        ]
        
        for tour_data in virtual_tour_data:
            tour, created = VirtualTour.objects.get_or_create(
                title=tour_data["title"],
                defaults=tour_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created Virtual Tour: {tour.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Virtual Tour already exists: {tour.title}'))
        
        # Create Events
        current_date = timezone.now()
        events_data = [
            {
                "title": "Heritage Walk",
                "description": """
                    <p>Join us for an informative heritage walk through the magnificent Rajpipla Palace. Our expert guides will take you through the rich history and architectural marvels of this royal residence.</p>
                    <p><strong>Highlights:</strong></p>
                    <ul>
                        <li>Guided tour of the palace interiors</li>
                        <li>Stories of the royal family and their legacy</li>
                        <li>Architectural insights and historical anecdotes</li>
                        <li>Access to areas not usually open to the public</li>
                    </ul>
                """,
                "start_date": current_date + timezone.timedelta(days=7),
                "end_date": current_date + timezone.timedelta(days=7, hours=2),
                "location": "Rajpipla Palace Entrance",
                "palace": palace,
                "slug": "heritage-walk"
            },
            {
                "title": "Classical Music Evening",
                "description": """
                    <p>Experience an enchanting evening of classical music in the opulent surroundings of Rajpipla Palace. Renowned musicians will perform traditional Indian classical music, creating a magical atmosphere in this historic setting.</p>
                    <p><strong>Performers:</strong> Pt. Rakesh Chaurasia (Flute) and Shri Yogesh Samsi (Tabla)</p>
                    <p><strong>Timings:</strong> 6:00 PM to 8:30 PM</p>
                    <p><strong>Tickets:</strong> ₹500 per person (Includes refreshments)</p>
                """,
                "start_date": current_date + timezone.timedelta(days=14),
                "end_date": current_date + timezone.timedelta(days=14, hours=2, minutes=30),
                "location": "Palace Gardens",
                "palace": palace,
                "slug": "classical-music-evening"
            },
            {
                "title": "Royal Photography Exhibition",
                "description": """
                    <p>Explore the royal history of Rajpipla through this exclusive photography exhibition. Featuring rare photographs from the royal archives, this exhibition offers a glimpse into the life and times of the Rajpipla royal family.</p>
                    <p><strong>Special Attractions:</strong></p>
                    <ul>
                        <li>Rare photographs dating back to the early 20th century</li>
                        <li>Portraits of the Maharajas and their families</li>
                        <li>Images of royal ceremonies and celebrations</li>
                        <li>Interactive displays with historical information</li>
                    </ul>
                    <p><strong>Duration:</strong> 10 days</p>
                """,
                "start_date": current_date + timezone.timedelta(days=21),
                "end_date": current_date + timezone.timedelta(days=31),
                "location": "Palace Exhibition Hall",
                "palace": palace,
                "slug": "royal-photography-exhibition"
            },
            {
                "title": "Traditional Craft Fair",
                "description": """
                    <p>Discover the rich craft traditions of Gujarat at our Traditional Craft Fair. Artisans from across the state will showcase and sell their handmade products, offering visitors a chance to take home authentic Gujarati crafts.</p>
                    <p><strong>Featured Crafts:</strong></p>
                    <ul>
                        <li>Patola silk sarees from Patan</li>
                        <li>Terracotta pottery from Khambhat</li>
                        <li>Bandhani textiles from Jamnagar</li>
                        <li>Wooden toys from Sankheda</li>
                        <li>Handicrafts from tribal artisans of the region</li>
                    </ul>
                    <p><strong>Workshops:</strong> Live demonstrations and interactive workshops will be held throughout the fair.</p>
                """,
                "start_date": current_date + timezone.timedelta(days=35),
                "end_date": current_date + timezone.timedelta(days=38),
                "location": "Palace Grounds",
                "palace": palace,
                "slug": "traditional-craft-fair"
            }
        ]
        
        for event_data in events_data:
            event, created = Event.objects.get_or_create(
                title=event_data["title"],
                defaults=event_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created Event: {event.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Event already exists: {event.title}'))
        
        self.stdout.write(self.style.SUCCESS('Initial data loaded successfully'))